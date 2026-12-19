"""Local inference on synthetic presets only."""
import hashlib
import json

import lightgbm as lgb
import numpy as np
from scipy.special import expit, logit

MANIFEST_SHA256 = '87cd8b62852078e66d97ed25714b34349d1f30c81fcec7116dd8c7af0781f52f'


def verified_bytes(path, expected_hash):
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != expected_hash:
        raise ValueError(f'SHA-256 mismatch: {path.name}')
    return data


def load_models(assets):
    manifest = json.loads(verified_bytes(assets / 'SHA256.json', MANIFEST_SHA256))
    frozen = json.loads(verified_bytes(assets / 'frozen.json', manifest['frozen.json']))
    cal = json.loads(verified_bytes(assets / 'calibrator.json', manifest['calibrator.json']))
    model_name = 'HIPO_v2_Full.txt'
    model_hash = manifest[model_name]
    if model_hash != cal['source_model_sha256'] or model_hash != frozen['model_sha256']:
        raise ValueError('HIPO model SHA-256 does not match the frozen configuration.')
    if (cal['type'] != 'logistic_on_logit' or not np.isfinite(cal['slope'])
            or cal['slope'] <= 0 or not np.isfinite(cal['intercept'])
            or not 0 < cal['epsilon'] < 0.5):
        raise ValueError('Unexpected calibration configuration.')
    threshold = frozen['calibrated_threshold']
    cooldown = frozen['cooldown_minutes']
    raw_threshold = frozen['raw_threshold']
    if (frozen['comparison'] != '>=' or not 0 < raw_threshold < 1
            or not 0 < threshold < 1 or type(cooldown) is not int or cooldown <= 0):
        raise ValueError('Unexpected frozen alarm configuration.')
    mapped = float(expit(cal['slope'] * logit(raw_threshold) + cal['intercept']))
    if not np.isclose(mapped, threshold, rtol=0, atol=1e-12):
        raise ValueError('Calibrated threshold mismatch.')
    reg = lgb.Booster(model_str=verified_bytes(assets / 'REG_900.txt', manifest['REG_900.txt']).decode('utf-8'))
    hypo = lgb.Booster(model_str=verified_bytes(assets / model_name, model_hash).decode('utf-8'))
    expected = ['CGM_t_minus25', 'CGM_t_minus20', 'CGM_t_minus15', 'CGM_t_minus10', 'CGM_t_minus5', 'CGM_t']
    if (reg.num_feature() != 6 or hypo.feature_name() != expected
            or reg.num_trees() != 900 or hypo.num_trees() != 1500):
        raise ValueError('Unexpected model schema.')
    return reg, hypo, cal, threshold, cooldown


def online_states(times, readings):
    """Use only the current prefix. A gap starts a new five-minute segment."""
    if len(times) != len(readings) or not np.isfinite(times).all() or np.any(np.diff(times) <= 0):
        raise ValueError('Invalid simulation timeline.')
    start, recovered_since, active = 0, None, False
    rows = []
    for i, (minute, value) in enumerate(zip(times, readings)):
        if not np.isfinite(value) or value <= 0:
            raise ValueError('Invalid synthetic glucose.')
        if i and minute - times[i-1] != 5:
            start, recovered_since, active = i, None, False
        if value < 70:
            active, recovered_since, state = True, None, 'ACTIVE_LOW'
        else:
            if recovered_since is None:
                recovered_since = minute
            if minute - recovered_since >= 15:
                active, state = False, 'AT_RISK'
            else:
                state = 'RECOVERING' if active else 'UNKNOWN'
        eligible = state == 'AT_RISK' and i - start >= 5
        rows.append(dict(state=state, prediction_eligible=eligible,
                         features=readings[i-5:i+1] if eligible else None))
    return rows


def replay(times, positions, risks, threshold, cooldown):
    alerts = []
    for i in positions:
        if risks[i] >= threshold and (not alerts or times[i] - times[alerts[-1]] >= cooldown):
            alerts.append(i)
    return alerts
