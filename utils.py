"""Các hàm dùng chung cho ba notebook bài tập."""
import math
from pathlib import Path

import pandas as pd

DATA_DIR = Path(__file__).resolve().parent / 'data-stock'
TICKERS = ('ACB', 'DXG', 'FLC', 'FPT', 'VJC', 'VNM')
PRICE_LABEL = 'Giá đóng cửa điều chỉnh (nghìn đồng)'


def load_prices(tickers=TICKERS):
    """Đọc giá đóng cửa điều chỉnh, trả về bảng: mỗi dòng một ngày, mỗi cột một mã.

    Dùng <CloseFixed> thay cho <Close>: giá gốc rơi mạnh vào ngày chia tách,
    thưởng cổ phiếu hoặc trả cổ tức dù giá trị nắm giữ không giảm.
    """
    frames = [
        pd.read_csv(
            DATA_DIR / f'excel_{ticker.lower()}.csv',
            usecols=['<Ticker>', '<DTYYYYMMDD>', '<CloseFixed>'],
            dtype={'<DTYYYYMMDD>': str},
        )
        for ticker in tickers
    ]
    df = pd.concat(frames, ignore_index=True).rename(
        columns={'<Ticker>': 'Name', '<DTYYYYMMDD>': 'Date', '<CloseFixed>': 'Price'}
    )
    df['Date'] = pd.to_datetime(df['Date'], format='%Y%m%d')
    return df.pivot(index='Date', columns='Name', values='Price')


def format_number(num):
    """Bỏ phần thập phân thừa: 3.0 -> '3', 0.1 -> '0.1'."""
    num = float(num)
    return str(int(num)) if num.is_integer() else str(num)


def format_polynomial(*coefs):
    """Dựng chuỗi đa thức từ hệ số bậc cao xuống thấp: (1, -2, 0) -> 'x² - 2x'."""
    if not all(math.isfinite(coef) for coef in coefs):
        raise ValueError('Hệ số phải là số hữu hạn')
    powers = {0: '', 1: 'x', 2: 'x²'}
    text = ''
    for power, coef in zip(range(len(coefs) - 1, -1, -1), coefs):
        if coef == 0:
            continue
        # Không viết hệ số 1 trước x
        value = '' if abs(coef) == 1 and power > 0 else format_number(abs(coef))
        if text:
            sign = ' - ' if coef < 0 else ' + '
        else:
            sign = '-' if coef < 0 else ''
        text += f'{sign}{value}{powers[power]}'
    return text or '0'
