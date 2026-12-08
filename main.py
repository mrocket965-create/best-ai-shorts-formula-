from pathlib import Path

ENTRY = "Hook0-2 06:00+balance↑,hand freezes:‘Richer—but wrong?’Cap≤3w,68px MontserratXB@64%,white/black edge;yellow/red/green keys.2-5 rule;5-10 claim;10-15 bridge/shortcut;15-20 quests;20-25 40×queue;25-28 testnet=$0;28-30 ‘Real USDC?’ AI75-85w,9:16,voice1.05×,CapCut-14LUFS.Lock series."

output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(ENTRY, encoding="utf-8")
