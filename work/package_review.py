"""Refresh the group review index, first-slot checklist and six submission files."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import json
from html import escape

data = json.loads(Path('data.json').read_text())
out = Path('../outputs')
folder = out / 'Group8-01a2b79f'
checklist = out / 'Member1_review.html'
head = checklist.read_text(encoding='utf8').split('<tbody>')[0]
url = 'https://www.youtube.com/watch?v=y6rqQDua9Oo'
plays = {}
for task in 'ABC':
    for row in data[task]:
        ts = row[-1].split()[1]
        minutes, seconds = map(int, ts.split(':'))
        key = (60 * minutes + seconds, row[3], row[5], row[6], row[1][-1])
        plays.setdefault(key, []).append(task + str(row[0]))

log = ['# Faculty video review', '',
       'The recording starts at match 04:17. The opening is unavailable. Times below use the current workbook. Video links start five seconds early.',
       '', '[Latest decisions](../review/full-recording.md) · [Coverage](../review/coverage.csv) · [Previous IDs](../review/event-map.csv)', '',
       'M1 covers 23 task rows across 21 plays. Watch video 00:00–15:43 and continue through 15:53 to check C7 with M2. M4 and M5 should also check C38 near elapsed minute 80.', '']
rows = []
previous = None
for (v, clock, team, zone, slot), ids in sorted(plays.items()):
    if slot != previous:
        log.extend(['', '## Member ' + slot, '',
                    '| Match | Video | Event IDs | Team | Zone |', '|---|---|---|---|---|'])
        previous = slot
    video = '%02d:%02d' % divmod(v, 60)
    link = f'{url}&t={max(0,v-5)}s'
    name = 'Bangladesh' if team == 'BD' else 'Nepal'
    label = ' + '.join(ids)
    log.append(f'| {clock} | [{video}]({link}) | {label} | {name} | {zone} |')
    if slot == '1' or label == 'C7':
        if label == 'C7':
            label = 'Shared · C7'
        rows.append(f'<tr><td><input type="checkbox" aria-label="Reviewed {label}"></td>'
                    f'<td>{clock}</td><td><a target="_blank" href="{escape(link)}">{video} ↗</a></td>'
                    f'<td>{label}</td><td>{name}</td><td>{zone}</td><td contenteditable="true"></td></tr>')
assert len(plays) == 113 and len(rows) == 22
Path('reviewlog.md').write_text('\n'.join(log)+'\n', encoding='utf8')
checklist.write_text(head+'<tbody>'+'\n'.join(rows)+'</tbody></table></html>\n', encoding='utf8')
with ZipFile(out / 'Group8_files.zip', 'w', ZIP_DEFLATED) as archive:
    for file in ['Group8.xlsx', 'Group8_analysis.ipynb', 'Group8_report.pdf',
                 'figures/entries.png', 'figures/fouls.png', 'figures/throws.png']:
        archive.write(folder / file, file)
