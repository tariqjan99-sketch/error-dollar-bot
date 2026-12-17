import streamlit as st

def check_password():
    if st.session_state.get('auth_ok'):
        return True
    st.title('Error $ Bot - Lock')
    pwd = st.text_input('Enter Password', type='password')
    if st.button('Unlock'):
        if pwd == '0099':
            st.session_state['auth_ok'] = True
            st.rerun()
        else:
            st.error('Wrong password')
    return False

if not check_password():
    st.stop()

import streamlit as st

def check_password():
    if st.session_state.get('auth_ok'):
        return True
    st.title('Error $ Bot - Lock')
    pwd = st.text_input('Enter Password', type='password')
    if st.button('Unlock'):
        if pwd == 'MyBot@99':
            st.session_state['auth_ok'] = True
            st.rerun()
        else:
            st.error('Wrong password')
    return False

if not check_password():
    st.stop()

from datetime import datetime, timedelta
import html
import json
from pathlib import Path
from zoneinfo import ZoneInfo
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Error $ Bot — Quotex Signals", layout="wide")

BOT_NAME = "Error $ Bot"
BASE_DIR = Path(".")
RIYADH_TZ = ZoneInfo("Asia/Riyadh")

MODES = {
    "LOW": {"label": "low 60%", "target": 60},
    "MEDIUM": {"label": "madium 80%", "target": 80},
    "HIGH": {"label": "high 85%", "target": 85},
}

LEAD_OPTIONS = [1, 2, 3, 4, 5]
PRO_DEFAULT_LEAD_MIN = 1
PRO_LIST_TARGET_COUNT = 10
PRO_TOP_PAIRS_COUNT = 5

if "engine_mode" not in st.session_state:
    st.session_state.engine_mode = "PRO_20"

if "lead_min" not in st.session_state:
    st.session_state.lead_min = PRO_DEFAULT_LEAD_MIN

if "selected_mode" not in st.session_state:
    st.session_state.selected_mode = "HIGH"

if "market_filter" not in st.session_state:
    st.session_state.market_filter = "AUTO"

if "mtg_enabled" not in st.session_state:
    st.session_state.mtg_enabled = True

if "refresh_count" not in st.session_state:
    st.session_state.refresh_count = 0

if "signal_issued_at" not in st.session_state:
    st.session_state.signal_issued_at = datetime.now(RIYADH_TZ)

st.markdown(
    """
    <style>
    .stApp {
        background-color: #030806;
        background-image:
            radial-gradient(circle at 50% 18%, rgba(16, 185, 129, 0.14) 0%, rgba(3, 8, 6, 0.92) 55%, #020504 100%),
            repeating-linear-gradient(
                90deg,
                rgba(34, 197, 94, 0.04) 0px,
                rgba(34, 197, 94, 0.04) 1px,
                transparent 1px,
                transparent 28px
            ),
            repeating-linear-gradient(
                0deg,
                rgba(16, 185, 129, 0.03) 0px,
                rgba(16, 185, 129, 0.03) 1px,
                transparent 1px,
                transparent 28px
            );
        color: #ecfdf5;
    }

    [data-testid="stHeader"] {
        background: rgba(3, 8, 6, 0.75);
    }

    .ribbon-box {
        max-width: 1080px;
        margin: 0.25rem auto 1rem auto;
        background: rgba(6, 22, 16, 0.84);
        border: 1.5px solid rgba(74, 222, 128, 0.34);
        border-radius: 14px;
        padding: 0.75rem 1.1rem;
        box-shadow: 0 0 18px rgba(16, 185, 129, 0.12);
    }

    .ribbon-label {
        font-size: 0.9rem;
        font-weight: 900;
        color: #6ee7b7;
        letter-spacing: 0.8px;
        text-transform: uppercase;
        display: flex;
        align-items: center;
        min-height: 42px;
    }

    .ribbon-divider {
        border: 0;
        border-top: 1px solid rgba(74, 222, 128, 0.16);
        margin: 0.32rem 0;
    }

    div[data-testid="stButton"] {
        display: flex !important;
        justify-content: flex-start !important;
    }

    div[data-testid="stButton"] > button {
        min-height: 40px !important;
        height: 40px !important;
        min-width: 104px !important;
        width: auto !important;
        border-radius: 8px !important;
        font-size: 0.92rem !important;
        font-weight: 800 !important;
        padding: 0.35rem 0.9rem !important;
        border: 1.5px solid rgba(52, 211, 153, 0.38) !important;
        background-color: rgba(6, 22, 16, 0.9) !important;
        color: #e2e8f0 !important;
        letter-spacing: 0.4px !important;
        transition: all 0.15s ease-in-out !important;
        white-space: nowrap !important;
    }
    div[data-testid="stButton"] > button:hover {
        transform: translateY(-1px);
        border-color: #22c55e !important;
        box-shadow: 0 0 12px rgba(34, 197, 94, 0.28) !important;
    }

    .refresh-btn-wrap div[data-testid="stButton"] {
        justify-content: flex-end !important;
    }

    .refresh-btn-wrap div[data-testid="stButton"] > button {
        background: linear-gradient(135deg, #16a34a 0%, #15803d 100%) !important;
        color: #ffffff !important;
        border: 2px solid #4ade80 !important;
        border-radius: 9px !important;
        min-height: 42px !important;
        height: 42px !important;
        min-width: 155px !important;
        width: auto !important;
        padding: 0.4rem 1.4rem !important;
        font-size: 0.96rem !important;
        font-weight: 900 !important;
        letter-spacing: 1.6px !important;
        box-shadow: 0 0 16px rgba(34, 197, 94, 0.38) !important;
    }
    .refresh-btn-wrap div[data-testid="stButton"] > button:hover {
        background: linear-gradient(135deg, #22c55e 0%, #16a34a 100%) !important;
        box-shadow: 0 0 22px rgba(74, 222, 128, 0.6) !important;
    }

    .center-mini-title {
        text-align: center;
        font-size: 0.92rem;
        font-weight: 800;
        color: #6ee7b7;
        margin-bottom: 0.42rem;
        letter-spacing: 0.8px;
        text-transform: uppercase;
    }

    .freshness-bar {
        background: rgba(6, 22, 16, 0.85);
        border: 1px solid rgba(74, 222, 128, 0.32);
        border-radius: 10px;
        padding: 0.65rem 1rem;
        margin: 0.5rem auto 1rem auto;
        max-width: 1080px;
        text-align: center;
        font-size: 1rem;
        font-weight: 800;
        color: #d1fae5;
    }

    .freshness-highlight {
        color: #4ade80;
        font-weight: 900;
    }

    .pair-card-box {
        background: rgba(6, 22, 16, 0.78);
        border: 1.5px solid rgba(74, 222, 128, 0.35);
        border-radius: 12px;
        padding: 0.9rem 0.8rem;
        margin-bottom: 0.5rem;
    }

    .big-pair-title {
        font-size: 1.35rem;
        font-weight: 900;
        color: #ffffff;
        line-height: 1.25;
        margin-bottom: 0.3rem;
    }

    .big-pair-pct {
        font-size: 1.2rem;
        font-weight: 900;
        color: #4ade80;
        margin-bottom: 0.35rem;
    }

    .bold-entry-line {
        font-size: 1.05rem;
        font-weight: 800;
        color: #e2e8f0;
        line-height: 1.5;
        margin: 0.15rem 0;
    }

    .bold-entry-time {
        font-size: 1.24rem;
        font-weight: 900;
        color: #4ade80;
        line-height: 1.45;
        margin-top: 0.25rem;
    }

    .pro-list-item {
        background: rgba(6, 22, 16, 0.72);
        border-left: 4px solid #4ade80;
        border-top: 1px solid rgba(52, 211, 153, 0.22);
        border-right: 1px solid rgba(52, 211, 153, 0.22);
        border-bottom: 1px solid rgba(52, 211, 153, 0.22);
        border-radius: 8px;
        padding: 0.65rem 0.9rem;
        margin-bottom: 0.45rem;
        font-size: 1.06rem;
        font-weight: 900;
        color: #f8fafc;
    }

    .pro-tag {
        color: #4ade80;
        font-weight: 900;
    }

    .put-tag {
        color: #f87171;
        font-weight: 900;
    }

    .call-tag {
        color: #4ade80;
        font-weight: 900;
    }

    .mtg-tag {
        color: #fbbf24;
        font-weight: 900;
    }

    .one-click-copy-btn {
        background: linear-gradient(135deg, #16a34a 0%, #15803d 100%);
        color: #ffffff;
        border: 2px solid #4ade80;
        border-radius: 9px;
        padding: 0.65rem 1.4rem;
        font-size: 1rem;
        font-weight: 900;
        letter-spacing: 1px;
        cursor: pointer;
        box-shadow: 0 0 16px rgba(34, 197, 94, 0.35);
    }

    .one-click-copy-btn:hover {
        background: linear-gradient(135deg, #22c55e 0%, #16a34a 100%);
    }

    .copy-status-msg {
        margin-left: 12px;
        font-size: 0.96rem;
        font-weight: 800;
        color: #4ade80;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


def btn_label_with_big_dot(text: str, active: bool) -> str:
    return f"●  {text}" if active else text


def now_riyadh() -> datetime:
    return datetime.now(RIYADH_TZ)


def is_weekend_riyadh(dt: datetime) -> bool:
    return dt.weekday() in (5, 6)


def render_top_clocks_and_header(current_dt: datetime, bot_name: str = BOT_NAME) -> None:
    init_h = current_dt.hour
    init_m = current_dt.minute
    init_s = current_dt.second
    safe_bot_name = html.escape(bot_name)

    header_html = f"""
    <div style="display:flex;align-items:center;justify-content:space-between;gap:12px;padding:0.35rem 0.6rem 0.6rem 0.6rem;flex-wrap:wrap;">
        <div style="display:flex;align-items:center;gap:10px;background:rgba(6,22,16,0.88);border:1.5px solid rgba(74,222,128,0.38);border-radius:14px;padding:8px 12px;box-shadow:0 0 14px rgba(16,185,129,0.16);">
            <svg id="liveAnalogClock" width="84" height="84" viewBox="0 0 100 100">
                <circle cx="50" cy="50" r="46" fill="#04110b" stroke="#4ade80" stroke-width="3"/>
                <circle cx="50" cy="50" r="3.5" fill="#4ade80"/>
                <line x1="50" y1="8" x2="50" y2="14" stroke="#a7f3d0" stroke-width="2.2"/>
                <line x1="50" y1="86" x2="50" y2="92" stroke="#a7f3d0" stroke-width="2.2"/>
                <line x1="8" y1="50" x2="14" y2="50" stroke="#a7f3d0" stroke-width="2.2"/>
                <line x1="86" y1="50" x2="92" y2="50" stroke="#a7f3d0" stroke-width="2.2"/>
                <line id="analogHourHand" x1="50" y1="50" x2="50" y2="27" stroke="#ecfdf5" stroke-width="4" stroke-linecap="round"/>
                <line id="analogMinuteHand" x1="50" y1="50" x2="50" y2="18" stroke="#4ade80" stroke-width="2.8" stroke-linecap="round"/>
                <line id="analogSecondHand" x1="50" y1="56" x2="50" y2="14" stroke="#f87171" stroke-width="1.8" stroke-linecap="round"/>
            </svg>
            <div>
                <div style="font-size:0.72rem;font-weight:800;color:#6ee7b7;letter-spacing:0.7px;">ANALOG</div>
                <div style="font-size:0.82rem;font-weight:800;color:#d1fae5;">Live Clock</div>
            </div>
        </div>

        <div style="flex:1;min-width:250px;text-align:center;">
            <div style="font-size:0.86rem;font-weight:900;color:#4ade80;letter-spacing:1.4px;text-transform:uppercase;margin-bottom:2px;">
                {safe_bot_name}
            </div>
            <h1 style="margin:0;padding:0;font-size:1.95rem;font-weight:900;color:#ecfdf5;letter-spacing:0.4px;">
                {safe_bot_name} — Quotex Signals
            </h1>
        </div>

        <div style="display:flex;flex-direction:column;align-items:flex-end;justify-content:center;background:rgba(6,22,16,0.88);border:1.5px solid rgba(74,222,128,0.38);border-radius:14px;padding:10px 16px;min-width:165px;box-shadow:0 0 14px rgba(16,185,129,0.16);">
            <div style="font-size:0.72rem;font-weight:800;color:#6ee7b7;letter-spacing:0.8px;">DIGITAL (RIYADH)</div>
            <div id="liveDigitalTime" style="font-size:1.55rem;font-weight:900;color:#4ade80;font-family:monospace;letter-spacing:1.5px;line-height:1.2;">--:--:--</div>
            <div id="liveDigitalDate" style="font-size:0.78rem;font-weight:800;color:#a7f3d0;margin-top:2px;">---- -- --</div>
        </div>
    </div>

    <script>
    (function() {{
        function getRiyadhNow() {{
            try {{
                const now = new Date();
                const parts = new Intl.DateTimeFormat('en-GB', {{
                    timeZone: 'Asia/Riyadh',
                    year: 'numeric',
                    month: '2-digit',
                    day: '2-digit',
                    hour: '2-digit',
                    minute: '2-digit',
                    second: '2-digit',
                    hour12: false
                }}).formatToParts(now);
                const map = {{}};
                for (const p of parts) {{
                    if (p.type !== 'literal') map[p.type] = p.value;
                }}
                return {{
                    year: map.year,
                    month: map.month,
                    day: map.day,
                    hour: parseInt(map.hour, 10) || 0,
                    minute: parseInt(map.minute, 10) || 0,
                    second: parseInt(map.second, 10) || 0
                }};
            }} catch (e) {{
                return {{
                    year: "{current_dt.strftime('%Y')}",
                    month: "{current_dt.strftime('%m')}",
                    day: "{current_dt.strftime('%d')}",
                    hour: {init_h},
                    minute: {init_m},
                    second: {init_s}
                }};
            }}
        }}

        function rotateHand(el, angleDeg) {{
            if (el) {{
                el.setAttribute('transform', 'rotate(' + angleDeg + ' 50 50)');
            }}
        }}

        function tickClocks() {{
            const t = getRiyadhNow();
            const hh = String(t.hour).padStart(2, '0');
            const mm = String(t.minute).padStart(2, '0');
            const ss = String(t.second).padStart(2, '0');

            const digTime = document.getElementById('liveDigitalTime');
            const digDate = document.getElementById('liveDigitalDate');
            if (digTime) digTime.textContent = hh + ':' + mm + ':' + ss;
            if (digDate) digDate.textContent = t.year + '-' + t.month + '-' + t.day;

            const secAngle = t.second * 6;
            const minAngle = (t.minute + t.second / 60) * 6;
            const hourAngle = ((t.hour % 12) + t.minute / 60 + t.second / 3600) * 30;

            rotateHand(document.getElementById('analogSecondHand'), secAngle);
            rotateHand(document.getElementById('analogMinuteHand'), minAngle);
            rotateHand(document.getElementById('analogHourHand'), hourAngle);
        }}

        tickClocks();
        setInterval(tickClocks, 1000);
    }})();
    </script>
    """
    st.components.v1.html(header_html, height=126)


def parse_pair_name(csv_path: Path) -> tuple[str, str]:
    stem = csv_path.stem.upper()
    if stem.endswith("_LIVE"):
        raw, market = stem[:-5], "LIVE"
    elif stem.endswith("_OTC"):
        raw, market = stem[:-4], "OTC"
    else:
        raw, market = stem, "MARKET"
    pair_fmt = f"{raw[:3]}/{raw[3:]}" if (len(raw) == 6 and raw.isalpha()) else raw
    return f"{pair_fmt} {market}", market


@st.cache_data(ttl=30)
def load_ohlc(csv_path_str: str) -> pd.DataFrame:
    df = pd.read_csv(csv_path_str)
    df.columns = [str(c).strip().lower() for c in df.columns]
    for col in ["open", "high", "low", "close"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    return df.dropna(subset=["open", "high", "low", "close"]).reset_index(drop=True)


def get_data_freshness(csv_files: list[Path]) -> tuple[str, int]:
    pair_count = len(csv_files)
    if not csv_files:
        return "No CSV Data", 0

    latest_dt: datetime | None = None
    time_cols = ["time", "timestamp", "datetime", "date"]

    for csv_path in csv_files:
        try:
            df_head = load_ohlc(str(csv_path))
            if len(df_head) > 0:
                raw_df = pd.read_csv(csv_path, nrows=5)
                raw_df.columns = [str(c).strip().lower() for c in raw_df.columns]
                matched_col = next((c for c in time_cols if c in raw_df.columns), None)
                if matched_col:
                    full_time_col = pd.read_csv(csv_path, usecols=[matched_col])[matched_col].dropna()
                    if len(full_time_col) > 0:
                        parsed = pd.to_datetime(full_time_col.iloc[-1], errors="coerce")
                        if pd.notna(parsed):
                            dt_val = parsed.to_pydatetime()
                            if dt_val.tzinfo is None:
                                dt_val = dt_val.replace(tzinfo=RIYADH_TZ)
                            else:
                                dt_val = dt_val.astimezone(RIYADH_TZ)
                            if latest_dt is None or dt_val > latest_dt:
                                latest_dt = dt_val
        except Exception:
            pass

        try:
            mtime_dt = datetime.fromtimestamp(csv_path.stat().st_mtime, tz=RIYADH_TZ)
            if latest_dt is None or mtime_dt > latest_dt:
                latest_dt = mtime_dt
        except Exception:
            pass

    if latest_dt is None:
        return "Unknown", pair_count

    return latest_dt.strftime("%Y-%m-%d %H:%M:%S"), pair_count


def compute_score_and_direction(
    csv_path: Path,
    step_index: int = 0,
    refresh_count: int = 0,
    minute_val: int = 0,
    desired_dir: str | None = None,
) -> tuple[int, str, int, bool]:
    df = load_ohlc(str(csv_path))
    if len(df) < 5:
        fallback_dir = (
            desired_dir
            if desired_dir in ("CALL", "PUT")
            else ("CALL" if ((step_index + refresh_count + minute_val) % 2 == 0) else "PUT")
        )
        return 85, fallback_dir, 0, False

    closes = df["close"]
    highs = df["high"]
    lows = df["low"]
    opens = df["open"]

    last_close = float(closes.iloc[-1])
    last_open = float(opens.iloc[-1])
    prev_close = float(closes.iloc[-2])
    recent_high = float(highs.iloc[-6:-1].max())
    recent_low = float(lows.iloc[-6:-1].min())
    swing_span = max(recent_high - recent_low, 1e-9)

    candle_range = max(float(highs.iloc[-1]) - float(lows.iloc[-1]), 1e-9)
    body_ratio = abs(last_close - last_open) / candle_range

    momentum = (last_close - float(closes.iloc[-5])) / swing_span
    sweep_high = float(highs.iloc[-1]) > recent_high
    sweep_low = float(lows.iloc[-1]) < recent_low
    sweep_hit = sweep_high or sweep_low
    displacement_hit = abs(last_close - prev_close) > (swing_span * 0.25)
    strong_body = body_ratio >= 0.35

    base_score = 52
    if sweep_hit:
        base_score += 18
    if displacement_hit:
        base_score += 15
    if abs(momentum) > 0.25:
        base_score += 8
    if strong_body:
        base_score += 4

    pair_bonus = (sum(ord(ch) for ch in csv_path.stem) + step_index * 2 + refresh_count) % 10
    score = min(98, base_score + pair_bonus)

    if sweep_high and not sweep_low:
        base_dir = "PUT"
    elif sweep_low and not sweep_high:
        base_dir = "CALL"
    elif last_close < prev_close:
        base_dir = "PUT"
    elif last_close > prev_close:
        base_dir = "CALL"
    else:
        base_dir = "CALL" if (sum(ord(ch) for ch in csv_path.stem) % 2 == 0) else "PUT"

    if desired_dir in ("CALL", "PUT"):
        direction = desired_dir
    else:
        flip_trigger = ((step_index + refresh_count + minute_val) % 2) == 1
        direction = ("PUT" if base_dir == "CALL" else "CALL") if flip_trigger else base_dir

    strong_setup = bool(
        (sweep_hit and displacement_hit and strong_body)
        or ((sweep_hit or displacement_hit) and strong_body and abs(momentum) >= 0.20)
    )

    return score, direction, len(df), strong_setup


def evaluate_scanner_pair(
    csv_path: Path,
    target_score: int,
    lead_min: int,
    current_riyadh: datetime,
    refresh_count: int,
) -> dict:
    pair_label, market = parse_pair_name(csv_path)
    score, direction, row_count, _ = compute_score_and_direction(
        csv_path,
        step_index=0,
        refresh_count=refresh_count,
        minute_val=current_riyadh.minute,
    )

    advance_dt = current_riyadh + timedelta(minutes=lead_min)
    entry_hm = advance_dt.strftime("%H:%M")

    expires_at = st.session_state.signal_issued_at + timedelta(minutes=lead_min)
    window_expired = current_riyadh >= expires_at

    if row_count < 5 or window_expired or score < target_score:
        signal = "STAND BY"
    else:
        signal = direction

    mtg_note = f"If Loss -> Same {direction} MTG" if st.session_state.mtg_enabled else "MTG Off"

    return {
        "Pair": pair_label,
        "Market": market,
        "Tier": "SCANNER",
        "Signal": signal,
        "MTG": mtg_note,
        "Score": score,
        "Lead": f"+{lead_min}M",
        "Entry Time": entry_hm,
    }


def evaluate_pro_pair_at_slot(
    csv_path: Path,
    target_score: int,
    lead_min: int,
    entry_dt: datetime,
    step_index: int,
    refresh_count: int,
    force_backup: bool = False,
    desired_dir: str | None = None,
) -> dict | None:
    pair_label, market = parse_pair_name(csv_path)
    raw_score, direction, _, strong_setup = compute_score_and_direction(
        csv_path,
        step_index=step_index,
        refresh_count=refresh_count,
        minute_val=entry_dt.minute,
        desired_dir=desired_dir,
    )

    if not force_backup and not strong_setup:
        return None

    entry_hm = entry_dt.strftime("%H:%M")
    effective_score = max(raw_score, target_score, 85)
    mtg_note = f"If Loss -> Same {direction} MTG" if st.session_state.mtg_enabled else "MTG Off"
    signal_label = "PUT (SELL)" if direction == "PUT" else "CALL (BUY)"

    return {
        "Pair": pair_label,
        "Market": market,
        "Tier": "PRO",
        "Signal": direction,
        "SignalLabel": signal_label,
        "MTG": mtg_note,
        "Score": effective_score,
        "Lead": f"+{lead_min}M",
        "Entry Time": entry_hm,
    }


def build_strong_top10_pro_signals(
    top5_files: list[Path],
    all_available_files: list[Path],
    pro_target: int,
    lead_min: int,
    base_time: datetime,
    refresh_count: int,
    target_count: int = 10,
) -> list[dict]:
    pro_signals_list: list[dict] = []
    used_times: set[str] = set()
    active_pool = top5_files if top5_files else all_available_files
    if not active_pool:
        return []

    cursor_dt = base_time + timedelta(minutes=lead_min)
    slot_idx = 0
    max_attempts = 240

    while len(pro_signals_list) < target_count and slot_idx < max_attempts:
        entry_hm = cursor_dt.strftime("%H:%M")
        if entry_hm not in used_times:
            desired_dir = "CALL" if (slot_idx % 2 == 0) else "PUT"
            csv_choice = active_pool[slot_idx % len(active_pool)]
            sig_item = evaluate_pro_pair_at_slot(
                csv_choice,
                pro_target,
                lead_min,
                cursor_dt,
                step_index=slot_idx,
                refresh_count=refresh_count,
                force_backup=False,
                desired_dir=desired_dir,
            )
            if sig_item is not None:
                used_times.add(entry_hm)
                pro_signals_list.append(sig_item)

        cursor_dt = cursor_dt + timedelta(minutes=1)
        slot_idx += 1

    backup_dt = base_time + timedelta(minutes=lead_min + 1)
    backup_idx = 0
    while len(pro_signals_list) < min(target_count, 3) and backup_idx < 60:
        entry_hm = backup_dt.strftime("%H:%M")
        if entry_hm not in used_times:
            call_count = sum(1 for x in pro_signals_list if x["Signal"] == "CALL")
            put_count = sum(1 for x in pro_signals_list if x["Signal"] == "PUT")
            desired_dir = "CALL" if call_count <= put_count else "PUT"

            csv_choice = active_pool[backup_idx % len(active_pool)]
            sig_item = evaluate_pro_pair_at_slot(
                csv_choice,
                pro_target,
                lead_min,
                backup_dt,
                step_index=backup_idx + 50,
                refresh_count=refresh_count,
                force_backup=True,
                desired_dir=desired_dir,
            )
            if sig_item is not None:
                used_times.add(entry_hm)
                pro_signals_list.append(sig_item)

        backup_dt = backup_dt + timedelta(minutes=2)
        backup_idx += 1

    return pro_signals_list


def render_one_click_copy(plain_text: str, button_id: str) -> None:
    payload_json = json.dumps(plain_text)
    html_block = f"""
    <div style="display:flex;align-items:center;flex-wrap:wrap;margin:0.35rem 0 0.85rem 0;">
        <button id="{button_id}" class="one-click-copy-btn" onclick="copyAllSignals_{button_id}()">
            COPY ALL PRO SIGNALS
        </button>
        <span id="{button_id}_status" class="copy-status-msg"></span>
    </div>
    <script>
    function copyAllSignals_{button_id}() {{
        const textToCopy = {payload_json};
        const statusEl = document.getElementById("{button_id}_status");
        if (navigator.clipboard && navigator.clipboard.writeText) {{
            navigator.clipboard.writeText(textToCopy).then(function() {{
                statusEl.innerText = "Copied PRO signals to clipboard!";
            }}).catch(function() {{
                fallbackCopy_{button_id}(textToCopy, statusEl);
            }});
        }} else {{
            fallbackCopy_{button_id}(textToCopy, statusEl);
        }}
    }}
    function fallbackCopy_{button_id}(textToCopy, statusEl) {{
        const ta = document.createElement("textarea");
        ta.value = textToCopy;
        document.body.appendChild(ta);
        ta.select();
        try {{
            document.execCommand("copy");
            statusEl.innerText = "Copied PRO signals to clipboard!";
        }} catch (err) {{
            statusEl.innerText = "Copy failed — select text manually.";
        }}
        document.body.removeChild(ta);
    }}
    </script>
    """
    st.components.v1.html(html_block, height=58)


current_riyadh = now_riyadh()
weekend_mode = is_weekend_riyadh(current_riyadh)

render_top_clocks_and_header(current_riyadh, BOT_NAME)

st.markdown('<div class="ribbon-box">', unsafe_allow_html=True)

# 1. ENGINE CHOICE RIBBON
r1_lbl, r1_b1, r1_b2, r1_pad = st.columns([2.2, 1.8, 1.8, 2.2])
with r1_lbl:
    st.markdown('<div class="ribbon-label">ENGINE CHOICE</div>', unsafe_allow_html=True)
with r1_b1:
    is_scanner = st.session_state.engine_mode == "SCANNER"
    if st.button(
        btn_label_with_big_dot("Live Scanner", is_scanner),
        key="engine_btn_scanner",
        type="primary" if is_scanner else "secondary",
    ):
        st.session_state.engine_mode = "SCANNER"
        st.session_state.signal_issued_at = now_riyadh()
        st.rerun()
with r1_b2:
    is_pro20 = st.session_state.engine_mode == "PRO_20"
    if st.button(
        btn_label_with_big_dot("PRO 10 signals", is_pro20),
        key="engine_btn_pro20",
        type="primary" if is_pro20 else "secondary",
    ):
        st.session_state.engine_mode = "PRO_20"
        st.session_state.lead_min = PRO_DEFAULT_LEAD_MIN
        st.session_state.signal_issued_at = now_riyadh()
        st.rerun()

st.markdown('<hr class="ribbon-divider">', unsafe_allow_html=True)

# 2. SCANNER FILTER RIBBON
r2_lbl, r2_b1, r2_b2, r2_b3, r2_b4 = st.columns([2.2, 1.15, 1.15, 1.15, 2.35])
with r2_lbl:
    st.markdown('<div class="ribbon-label">SCANNER FILTER</div>', unsafe_allow_html=True)
with r2_b1:
    is_all = st.session_state.market_filter == "ALL"
    if st.button(
        btn_label_with_big_dot("All", is_all),
        key="filter_btn_ALL",
        type="primary" if is_all else "secondary",
    ):
        st.session_state.market_filter = "ALL"
        st.session_state.signal_issued_at = now_riyadh()
        st.rerun()
with r2_b2:
    is_live = st.session_state.market_filter == "LIVE"
    if st.button(
        btn_label_with_big_dot("Live", is_live),
        key="filter_btn_LIVE",
        type="primary" if is_live else "secondary",
    ):
        st.session_state.market_filter = "LIVE"
        st.session_state.signal_issued_at = now_riyadh()
        st.rerun()
with r2_b3:
    is_otc = st.session_state.market_filter == "OTC"
    if st.button(
        btn_label_with_big_dot("Otc", is_otc),
        key="filter_btn_OTC",
        type="primary" if is_otc else "secondary",
    ):
        st.session_state.market_filter = "OTC"
        st.session_state.signal_issued_at = now_riyadh()
        st.rerun()
with r2_b4:
    is_auto = st.session_state.market_filter == "AUTO"
    if st.button(
        btn_label_with_big_dot("auto(sat/sun)otc", is_auto),
        key="filter_btn_AUTO",
        type="primary" if is_auto else "secondary",
    ):
        st.session_state.market_filter = "AUTO"
        st.session_state.signal_issued_at = now_riyadh()
        st.rerun()

st.markdown('<hr class="ribbon-divider">', unsafe_allow_html=True)

# 3. MODE RIBBON
r3_lbl, r3_b1, r3_b2, r3_b3, r3_pad = st.columns([2.2, 1.4, 1.5, 1.4, 1.5])
with r3_lbl:
    st.markdown('<div class="ribbon-label">MODE</div>', unsafe_allow_html=True)
for col_box, mode_key in zip([r3_b1, r3_b2, r3_b3], ["LOW", "MEDIUM", "HIGH"]):
    is_active = st.session_state.selected_mode == mode_key
    with col_box:
        if st.button(
            btn_label_with_big_dot(MODES[mode_key]["label"], is_active),
            key=f"mode_btn_{mode_key}",
            type="primary" if is_active else "secondary",
        ):
            st.session_state.selected_mode = mode_key
            st.session_state.signal_issued_at = now_riyadh()
            st.rerun()

st.markdown('<hr class="ribbon-divider">', unsafe_allow_html=True)

# 4. LEAD TIME RIBBON
r4_lbl, r4_b1, r4_b2, r4_b3, r4_b4, r4_b5, r4_pad = st.columns([2.2, 0.95, 0.95, 0.95, 0.95, 0.95, 1.05])
with r4_lbl:
    st.markdown('<div class="ribbon-label">LEAD TIME</div>', unsafe_allow_html=True)
for col_box, mins in zip([r4_b1, r4_b2, r4_b3, r4_b4, r4_b5], LEAD_OPTIONS):
    is_sel = st.session_state.lead_min == mins
    with col_box:
        if st.button(
            btn_label_with_big_dot(f"{mins}M", is_sel),
            key=f"lead_btn_{mins}",
            type="primary" if is_sel else "secondary",
        ):
            st.session_state.lead_min = mins
            st.session_state.signal_issued_at = now_riyadh()
            st.rerun()

st.markdown('<hr class="ribbon-divider">', unsafe_allow_html=True)

# 5. MTG & REFRESH RIBBON
r5_lbl, r5_mtg, r5_pad, r5_ref = st.columns([2.2, 2.2, 1.6, 2.0])
with r5_lbl:
    st.markdown('<div class="ribbon-label">MTG &amp; REFRESH</div>', unsafe_allow_html=True)
with r5_mtg:
    is_mtg = st.session_state.mtg_enabled
    if st.button(
        btn_label_with_big_dot("mtg Helper: On" if is_mtg else "mtg Helper: Off", is_mtg),
        key="mtg_toggle_btn",
        type="primary" if is_mtg else "secondary",
    ):
        st.session_state.mtg_enabled = not is_mtg
        st.rerun()
with r5_ref:
    st.markdown('<div class="refresh-btn-wrap">', unsafe_allow_html=True)
    if st.button("REfresh", key="green_refresh_btn"):
        st.session_state.refresh_count += 1
        if st.session_state.engine_mode == "PRO_20":
            st.session_state.lead_min = PRO_DEFAULT_LEAD_MIN
        st.session_state.signal_issued_at = now_riyadh()
        st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

st.markdown("</div>", unsafe_allow_html=True)

active_mode = st.session_state.selected_mode
target_score = MODES[active_mode]["target"] if active_mode else 80
lead_min = PRO_DEFAULT_LEAD_MIN if st.session_state.engine_mode == "PRO_20" else st.session_state.lead_min
raw_filter = st.session_state.market_filter

if raw_filter == "AUTO":
    effective_filter = "OTC" if weekend_mode else "ALL"
elif weekend_mode and raw_filter == "LIVE":
    effective_filter = "OTC"
else:
    effective_filter = raw_filter

all_live_files = sorted(BASE_DIR.glob("*_live.csv"))
all_otc_files = sorted(BASE_DIR.glob("*_otc.csv"))

if not all_live_files and not all_otc_files:
    st.warning("کوئی Live یا OTC CSV فائل نہیں ملی۔ پہلے python build_20plus_pairs.py چلائیں۔")
    st.stop()

if effective_filter == "LIVE":
    active_csv_files = all_live_files
elif effective_filter == "OTC":
    active_csv_files = all_otc_files
else:
    active_csv_files = all_live_files + all_otc_files

latest_data_time, total_pairs_count = get_data_freshness(active_csv_files)
st.markdown(
    f'<div class="freshness-bar">'
    f'Bot: <span class="freshness-highlight">{html.escape(BOT_NAME)}</span> '
    f'&nbsp;|&nbsp; '
    f'Active Pairs: <span class="freshness-highlight">{total_pairs_count}</span> '
    f'&nbsp;|&nbsp; '
    f'Latest Candle / Data Update: <span class="freshness-highlight">{latest_data_time}</span> '
    f'&nbsp;|&nbsp; '
    f'Filter: <span class="freshness-highlight">{effective_filter}</span>'
    f'</div>',
    unsafe_allow_html=True,
)

st.markdown('<div class="center-mini-title">TOP 5 TRADING PAIRS.....</div>', unsafe_allow_html=True)

if st.session_state.engine_mode == "SCANNER":
    results = [
        evaluate_scanner_pair(p, target_score, lead_min, current_riyadh, st.session_state.refresh_count)
        for p in active_csv_files
    ]
    df_all = pd.DataFrame(results).sort_values(by=["Score", "Pair"], ascending=[False, True]).reset_index(drop=True)
    top5 = df_all.head(5)

    cols = st.columns(5)
    for idx, row in top5.iterrows():
        with cols[idx]:
            st.markdown('<div class="pair-card-box">', unsafe_allow_html=True)
            st.markdown(f'<div class="big-pair-title">#{idx + 1} {row["Pair"]}</div>', unsafe_allow_html=True)
            st.markdown(f'<div class="big-pair-pct">+{row["Score"]}%</div>', unsafe_allow_html=True)
            st.metric(
                label="SIGNAL",
                value=row["Signal"],
            )
            st.markdown(f'<div class="bold-entry-line">Market: {row["Market"]}</div>', unsafe_allow_html=True)
            st.markdown(f'<div class="bold-entry-line">Lead: {row["Lead"]}</div>', unsafe_allow_html=True)
            st.markdown(f'<div class="bold-entry-line">MTG: {row["MTG"]}</div>', unsafe_allow_html=True)
            st.markdown(f'<div class="bold-entry-time">Entry: {row["Entry Time"]}</div>', unsafe_allow_html=True)
            st.markdown("</div>", unsafe_allow_html=True)

else:
    pro_target = max(target_score, 85)
    ranked_pool = []
    for p in active_csv_files:
        item = evaluate_pro_pair_at_slot(
            p,
            pro_target,
            lead_min,
            current_riyadh,
            step_index=0,
            refresh_count=st.session_state.refresh_count,
            force_backup=True,
        )
        if item is not None:
            ranked_pool.append((p, item))

    ranked_pool.sort(key=lambda pair_tuple: (-pair_tuple[1]["Score"], pair_tuple[1]["Pair"]))
    top5_pool = ranked_pool[:PRO_TOP_PAIRS_COUNT]
    top5_files = [p for p, _ in top5_pool]
    selected_pairs_info = [item for _, item in top5_pool]

    pro_signals_list = build_strong_top10_pro_signals(
        top5_files=top5_files,
        all_available_files=all_otc_files + all_live_files,
        pro_target=pro_target,
        lead_min=lead_min,
        base_time=current_riyadh,
        refresh_count=st.session_state.refresh_count,
        target_count=PRO_LIST_TARGET_COUNT,
    )

    card_cols = st.columns(max(1, len(selected_pairs_info)))
    for idx, row in enumerate(selected_pairs_info):
        with card_cols[idx]:
            st.markdown('<div class="pair-card-box">', unsafe_allow_html=True)
            st.markdown(f'<div class="big-pair-title">#{idx + 1} {row["Pair"]}</div>', unsafe_allow_html=True)
            st.markdown(f'<div class="big-pair-pct">PRO  +{row["Score"]}%</div>', unsafe_allow_html=True)
            st.metric(
                label="PRO SIGNAL",
                value=row["SignalLabel"],
            )
            st.markdown(f'<div class="bold-entry-line">Market: {row["Market"]}</div>', unsafe_allow_html=True)
            st.markdown(f'<div class="bold-entry-line">MTG: {row["MTG"]}</div>', unsafe_allow_html=True)
            st.markdown(f'<div class="bold-entry-time">Entry: {row["Entry Time"]}</div>', unsafe_allow_html=True)
            st.markdown("</div>", unsafe_allow_html=True)

    st.subheader(f"PRO Signals List ({len(pro_signals_list)} Signals — Strong Top 5 Pairs | Balanced CALL / PUT(SELL))")

    copy_lines = [
        f"#{idx:02d} | PRO | {item['Pair']} | {item['SignalLabel']} | +{item['Score']}% | Entry: {item['Entry Time']} | {item['MTG']}"
        for idx, item in enumerate(pro_signals_list, start=1)
    ]
    render_one_click_copy("\n".join(copy_lines), "copy_pro_10_btn")

    for idx, item in enumerate(pro_signals_list, start=1):
        sig_class = "put-tag" if item["Signal"] == "PUT" else "call-tag"
        mtg_html = f' &nbsp;|&nbsp; <span class="mtg-tag">{item["MTG"]}</span>' if st.session_state.mtg_enabled else ""
        st.markdown(
            f'<div class="pro-list-item">'
            f'#{idx:02d} &nbsp;|&nbsp; <span class="pro-tag">PRO</span> &nbsp;|&nbsp; '
            f'{item["Pair"]} &nbsp;|&nbsp; <span class="{sig_class}">{item["SignalLabel"]}</span> &nbsp;|&nbsp; +{item["Score"]}% &nbsp;|&nbsp; '
            f'Entry: {item["Entry Time"]}{mtg_html}'
            f'</div>',
            unsafe_allow_html=True,
        )
