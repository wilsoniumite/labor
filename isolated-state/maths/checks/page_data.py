# Puts what the grid of ../index.html draws into the page, or checks that it is still what where.py says.
#   python where.py 7000 stats.json && python page_data.py write stats.json          python page_data.py
import json, re, sys, where
SEED = 3763                                             # the most usual of the 480 countries: where.py says how that was found
page = open('../index.html', encoding='utf-8').read(); mark = re.compile(r'(<script type="application/json" id="data">)(.*?)(</script>)', re.S)
now = where.picture(SEED)
if sys.argv[1:2] == ['write']:
    now['stats'] = json.load(open(sys.argv[2])); text = json.dumps(now, separators=(',', ':'))
    open('../index.html', 'w', encoding='utf-8', newline='\n').write(mark.sub(lambda m: m[1] + text + m[3], page)); print(f"written, {len(text)} letters")
else:
    has = json.loads(mark.search(page)[2]); has.pop('stats'); assert has == json.loads(json.dumps(now)); print("the page draws what the model says")
