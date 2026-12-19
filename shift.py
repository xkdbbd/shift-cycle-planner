#!/usr/bin/env python3
"""四班三倒排班计算器：锚点日 = Day 1，四天一循环。"""
import argparse, sys
from datetime import date, timedelta

CYCLE = [
    ("Day 1 · 中班", "15:10-23:40", "咖啡因截止 16:00"),
    ("Day 2 · 早班→夜班", "07:10-15:40 / 23:10-07:40", "咖啡因截止 10:00；夜里低碳"),
    ("Day 3 · 下夜班休息", "—", "睡眠优先，咖啡因截止 02:00"),
    ("Day 4 · 休息日", "—", "训练/采购日"),
]
DEFAULT_ANCHOR = date(2026, 12, 7)

def info(d, anchor):
    idx = (d - anchor).days % 4
    name, hours, note = CYCLE[idx]
    return idx + 1, name, hours, note

def main():
    p = argparse.ArgumentParser(description="四班三倒排班计算器")
    p.add_argument("day", nargs="?", help="YYYY-MM-DD，默认今天")
    p.add_argument("--anchor", default=str(DEFAULT_ANCHOR), help="锚点日期（=Day 1）")
    p.add_argument("--range", nargs=2, metavar=("START", "END"))
    p.add_argument("--ics", type=int, metavar="DAYS", help="导出未来N天 ICS 日历")
    a = p.parse_args()
    anchor = date.fromisoformat(a.anchor)
    if a.ics:
        print("BEGIN:VCALENDAR\r\nVERSION:2.0\r\nPRODID:-//shift-cycle-planner//CN")
        for i in range(a.ics):
            d = date.today() + timedelta(days=i)
            _, name, hours, note = info(d, anchor)
            print(f"BEGIN:VEVENT\r\nUID:{d}@shift\r\nDTSTART;VALUE=DATE:{d:%Y%m%d}\r\nSUMMARY:{name} {hours}\r\nDESCRIPTION:{note}\r\nEND:VEVENT")
        print("END:VCALENDAR"); return
    if a.range:
        d, end = date.fromisoformat(a.range[0]), date.fromisoformat(a.range[1])
        while d <= end:
            _, name, hours, _ = info(d, anchor)
            print(f"{d} {name} {hours}"); d += timedelta(days=1)
        return
    d = date.fromisoformat(a.day) if a.day else date.today()
    _, name, hours, note = info(d, anchor)
    print(f"{d}：{name}（{hours}）{note}")

if __name__ == "__main__":
    main()
