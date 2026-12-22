import pathlib, re

def A(overview, supplies, steps, ideas, tips, mistakes, faq):
    return dict(overview=overview, supplies=supplies, steps=steps, ideas=ideas, tips=tips, mistakes=mistakes, faq=faq)

ARTICLES = {
"winter-window-art-ideas": A(
"Window art turns plain glass into a glowing winter scene that looks beautiful from inside and from the street. The best designs use one strong focal point, repeated small shapes for rhythm, and plenty of empty glass so daylight still enters the room. Start simple, test on one corner pane, and build the scene in layers from background hills to foreground details.",
["White chalk marker or removable glass paint","Small round and flat brushes","Painter tape for straight borders","Paper templates, scissors and a pencil","Microfiber cloth and glass cleaner","Cotton swabs for cleaning edges","Optional: fake snow spray and a stencil"],
["Clean the glass: Wash both sides, dry fully, and remove dust so paint grips evenly.","Choose one theme: Pick snowmen, a village, pine trees or snowflakes instead of mixing everything.","Sketch the layout: Tape paper templates behind the glass or lightly mark the main shapes.","Paint the background: Add hills, moon and distant trees first with thin, even strokes.","Add the focal point: Paint the snowman, house or large snowflake in the center third.","Build details: Add windows, scarves, branches and dots once the first layer is dry.","Clean the edges: Use a damp cotton swab to sharpen lines and remove smudges.","Seal and style: Let it dry, add a garland or warm lights around the frame, and photograph at dusk."],
["Snowy village skyline: A row of simple houses with warm yellow windows reads clearly from far away.","Giant corner snowflakes: One large flake in each top corner frames the view without blocking light.","Pine forest border: Layered triangle trees along the bottom edge give instant winter depth.","Snowman family: Three round figures in different sizes add charm for a family room or classroom.","Frosted frame effect: Fake snow spray around the edges creates a cozy cabin feeling in minutes.","Starry night scene: Dots, a crescent moon and tiny houses suit a bedroom window."],
["Use warm white lights nearby so white paint glows instead of looking grey.","Repeat the same snowflake shape at three sizes for a designed look.","Leave the center of the glass mostly clear on small windows.","Test removal on a hidden corner before painting a full scene."],
["Painting on dirty or cold, damp glass, which causes streaks and peeling.","Filling every pane, which blocks daylight and looks cluttered.","Using permanent paint on rented or coated glass."],
[("How long does window art last?","Chalk marker and removable glass paint usually last several weeks indoors if the glass stays dry."),("How do I remove it?","Spray with glass cleaner, wait one minute, then wipe with a microfiber cloth."),("Can kids help?","Yes. Give children snowflake stencils and chalk markers on the lower panes.")]),
"cozy-winter-bedroom-ideas": A(
"A cozy winter bedroom is built in layers: warm bedding you can add or remove, soft light at more than one height, natural textures, and a calm color palette. The goal is a room that feels like a cabin retreat at night but still looks fresh and uncluttered in the morning.",
["Flannel or brushed cotton sheets","Chunky knit or faux fur throw","Two extra cushion covers in winter tones","Warm white fairy lights or a bedside lamp","Pine, cedar or cinnamon scented candle","Small tray for tea, book and glasses","Basket for spare blankets"],
["Start with the bed: Wash bedding, add flannel sheets, then layer a duvet and a folded throw at the foot.","Choose a palette: Pick two main colors such as cream and deep green, plus one accent like rust or gold.","Add texture: Mix knit, linen, wood and faux fur so the room feels warm even in photos.","Layer the lighting: Use a bedside lamp, fairy lights on the headboard and a candle for evening glow.","Style the nightstand: Keep only a lamp, a small plant or pine sprig, a book and a tray.","Warm the floor: Add a soft rug beside the bed so mornings feel comfortable.","Add winter scent: Light a pine or cinnamon candle for 30 minutes before bed, then blow it out.","Finish with one focal point: Hang a wreath, winter print or garland above the headboard."],
["Cabin plaid layers: A plaid throw over plain bedding gives instant lodge style.","All white winter bed: White bedding with cream knits looks like fresh snow and suits small rooms.","Deep green accents: Green cushions and a garland pair beautifully with warm wood.","Reading corner: One chair, a throw and a floor lamp create a winter retreat corner.","Window seat styling: Cushions, a folded blanket and fairy lights make a reading nook.","Minimal Scandinavian look: Pale wood, white walls and one black accent keep it calm."],
["Fold throws in thirds so the bed looks styled, not messy.","Use warm white bulbs around 2700K for a golden evening glow.","Repeat one color three times: cushion, throw and artwork.","Store summer bedding in a basket or under-bed box to reduce clutter."],
["Adding too many patterns at once, which makes the room feel busy.","Using only overhead light, which feels cold and flat.","Blocking radiators or vents with bedding and curtains."],
[("What is the warmest bedding layer?","A duvet plus a wool or chunky knit throw traps air and adds noticeable warmth."),("How many cushions look best?","Two sleeping pillows, two square cushions and one small lumbar cushion is a balanced formula."),("How do I make a small bedroom cozy?","Use light bedding, one textured throw, warm lighting and keep surfaces clear.")]),
"winter-mantel-decor-ideas": A(
"The mantel is the natural focal point of a winter living room. A good design has height on one side, a clear centerpiece, greenery that softens hard edges, and candlelight at different levels. Work in odd numbers, step back often, and keep anything flammable safely away from real flames.",
["Faux or fresh pine garland","Three to five candle holders in mixed heights","Mirror, wreath or winter artwork","Small houses, trees or lanterns","Ribbon, pinecones and dried oranges","Battery tea lights for safety","Removable hooks or mantel clips"],
["Clear the mantel: Remove everyday objects and dust the surface for a clean start.","Place the anchor: Hang a mirror, wreath or artwork centered above the mantel.","Lay the garland: Drape greenery along the front edge, letting it fall slightly at one end.","Add height: Group tall candle holders or a lantern on one side.","Balance the other side: Use a shorter stack of books, small trees or a bowl of pinecones.","Fill the middle: Add small houses or a low arrangement that does not block the anchor.","Add light: Place battery tea lights inside lanterns and between greenery.","Step back and edit: View from the doorway and remove one item if it feels crowded."],
["Classic pine and candlelight: Green garland, brass holders and white candles never date.","Snowy village mantel: Mini houses with warm windows create a storybook scene.","Minimal modern mantel: One garland, black candle holders and a round mirror.","Rustic woodland look: Pinecones, birch logs, dried oranges and linen ribbon.","White and gold glamour: White garland, gold trees and crystal holders.","Family photo mantel: Framed winter photos mixed with greenery and small ornaments."],
["Use groups of three or five for candles and trees.","Let garland hang lower on one side for a relaxed, natural line.","Repeat the metal finish of your fireplace tools or mirror frame.","Photograph the mantel at night to check the candle glow."],
["Placing real candles too close to greenery, ribbon or artwork.","Making both sides identical, which looks stiff.","Using a garland that is too short for the mantel width."],
[("How long should mantel garland be?","About one and a half times the mantel width allows a graceful drape."),("Fresh or faux greenery?","Faux lasts the whole season and is safer near heat; fresh smells wonderful but dries quickly."),("What can I use without a fireplace?","Style a console table, shelf or piano top with the same layering formula.")]),
"snowman-door-decor": A(
"A snowman front door is cheerful, inexpensive and easy to remove after the season. The secret is scale: large circles that fill the door, a simple face with strong contrast, and one colorful scarf that becomes the focal point. Use removable materials so paint and glass stay protected.",
["White paper, foam board or removable vinyl circles","Black and orange craft paper or felt","Long scarf or wide ribbon","Painter tape or removable adhesive dots","Scissors and a measuring tape","Optional: hat, mittens and battery lights","Weatherproof clear tape for outdoor doors"],
["Measure the door: Note the width and height so circles are large enough to read from the street.","Cut three circles: Make the bottom circle widest, the middle smaller and the head smallest.","Test the layout: Tape circles lightly and step back to check proportions.","Attach from bottom up: Fix the largest circle first, then stack the others with slight overlap.","Add the face: Place two black eyes, an orange triangle nose and a dotted smile.","Add buttons and arms: Three black buttons down the body and brown paper branch arms.","Style the scarf: Wrap a real scarf or ribbon between head and body and let one end hang.","Finish and protect: Add a hat, check edges are sealed, and keep the handle and lock clear."],
["Classic paper snowman: White circles, black buttons and a red scarf suit any door color.","Glass door snowman: Removable vinyl circles let light glow through at night.","Snowman wreath combo: A small wreath as the hat brim adds texture.","Classroom door version: Let each child decorate one snowflake around the snowman.","Rustic burlap scarf: Burlap and plaid ribbon give a farmhouse look.","Light up snowman: Battery fairy lights around the circles shine after dark."],
["Choose a scarf color that contrasts with your door paint.","Keep facial features large and simple so they read from a distance.","Use removable adhesive on painted doors and test a hidden spot first.","Add a small welcome sign or pine sprig at the base."],
["Using circles that are too small for a tall door.","Blocking the handle, lock, peephole or house number.","Using ordinary tape outdoors, which fails in cold and rain."],
[("Will it damage my door?","Removable dots and painter tape are usually safe; always test and remove slowly."),("How long does it last outdoors?","Foam board or vinyl lasts weeks; plain paper needs a covered porch."),("Can I reuse it next year?","Yes. Store flat circles and felt pieces in a large envelope or under a bed.")]),
"winter-wreath-ideas": A(
"A winter wreath welcomes guests before they reach the door and works long after the holidays if you choose pine, eucalyptus, berries or dried citrus. Balance is everything: a full base, one focal cluster, and ribbon that moves slightly in the breeze. Hang it at eye level and light it warmly at night.",
["Grapevine, foam or wire wreath base","Faux pine, eucalyptus or olive branches","Pinecones, berries or dried orange slices","Floral wire and wire cutters","Wide ribbon for a bow","Hot glue gun for indoor wreaths","Over door hook or removable outdoor hook"],
["Choose the base size: A 45 to 60 cm wreath suits most front doors.","Attach greenery: Wire branches in one direction, overlapping stems for fullness.","Check the shape: Hang it up and fill thin spots before adding decorations.","Add texture: Wire in pinecones, berries or dried oranges in small clusters.","Create a focal point: Place the largest cluster at the lower left or bottom center.","Tie the bow: Make a simple bow with long tails and wire it firmly to the base.","Add finishing touches: Tuck in a small sign, bells or battery fairy lights.","Hang and light: Center it at eye level and check the door still opens freely."],
["Classic pine and red berries: Timeless, colorful and visible from the street.","Eucalyptus winter wreath: Soft green leaves suit modern and neutral homes.","Dried orange and cinnamon: Warm color and gentle scent for a kitchen door.","White snowy wreath: Flocked branches, white berries and silver ribbon.","Minimal hoop wreath: A gold hoop with greenery on one side only.","Pinecone wreath: Layered pinecones with a plaid bow for rustic style."],
["Work in one direction around the base for a natural swirl.","Use odd numbers of pinecones and berry clusters.","Spray faux greenery lightly with water and shake off dust before styling.","Match ribbon color to your door or scarf on a snowman door."],
["Hanging the wreath too high, where it looks lost.","Using hot glue alone outdoors, where cold makes it brittle.","Adding decorations evenly everywhere with no focal point."],
[("How do I hang a wreath without nails?","Use an over door hook, a removable outdoor hook or a ribbon loop over the door."),("How long does a fresh wreath last?","Outdoors in cold weather, two to four weeks; mist it occasionally."),("Can I keep it after Christmas?","Yes. Remove red ornaments and keep pine, eucalyptus and pinecones all winter.")]),
"small-apartment-winter-decor": A(
"Small apartments need winter warmth without winter clutter. The formula is vertical decoration, multi purpose pieces, light colors with rich texture, and one styled zone instead of decorating every surface. When each item earns its place, even a studio can feel like a cozy winter retreat.",
["One chunky throw and two cushion covers","Warm white fairy lights with a timer","Removable wall hooks","Small tabletop tree or pine arrangement","Candle or wax warmer","Storage basket that doubles as decor","Window clings or a small wreath"],
["Choose one focal zone: Style the sofa, bed or window well instead of spreading decor thinly.","Declutter first: Clear surfaces so winter pieces stand out and the room feels larger.","Add textiles: One throw, two cushions and a soft rug add warmth without taking space.","Decorate vertically: Hang a wreath, garland or lights on walls and door frames.","Use the window: Add window art or a small wreath where daylight shows it off.","Layer lighting: Fairy lights, a lamp and a candle replace harsh overhead light.","Pick multi purpose decor: A basket holds blankets, a tray holds candles and books.","Edit weekly: Remove anything that blocks walking space or daily routines."],
["Studio sofa corner: Throw, cushions, fairy lights and a small tree on a side table.","Window winter scene: Window art plus a garland turns glass into free wall decor.","Kitchen shelf styling: Pine sprigs, dried oranges and a candle on one shelf.","Entryway moment: A wreath, small mat and basket by the door.","Bed as the focal point: Layered bedding and lights above the headboard.","Balcony glow: Outdoor lights and a lantern visible through glass doors."],
["Choose light base colors and add warmth through texture.","Use battery lights with timers to save outlets and effort.","Store off season decor in one labeled box under the bed.","Keep a clear path to doors, heaters and windows."],
["Buying a large tree or furniture piece that blocks movement.","Covering every surface, which makes a small room feel smaller.","Placing candles or textiles near heaters and curtains."],
[("What is the best small tree option?","A tabletop tree, wall tree made of lights, or a pine arrangement in a vase."),("How do I decorate without nails?","Removable hooks, tension rods, window clings and over door hangers."),("What colors make a small room feel warm?","Cream, warm white, soft green and wood tones with one deeper accent.")]),
}

CSS = """<style>
.winter-toc{box-sizing:border-box;margin:22px 0;padding:20px 22px;border-radius:16px;background:linear-gradient(135deg,#eef7fb,#ffffff);border:1px solid #cfe7f1;box-shadow:0 10px 26px rgba(7,59,92,.10)}
.winter-toc h2{margin:0 0 12px;font-size:1.25rem;color:#073b5c}
.winter-toc ol{margin:0;padding-left:22px;line-height:1.9}
.winter-toc a{color:#0b6e99;font-weight:600;text-decoration:none}
.winter-toc a:hover{text-decoration:underline}
.winter-detail{margin:30px 0;line-height:1.75}
.winter-detail h2{color:#073b5c;margin:28px 0 10px;scroll-margin-top:90px}
.winter-detail h3{color:#0b6e99;margin:20px 0 6px}
.winter-detail ol,.winter-detail ul{padding-left:24px;line-height:1.8}
.winter-detail li{margin:8px 0}
.winter-steps{counter-reset:step;list-style:none;padding-left:0}
.winter-steps li{position:relative;padding:14px 16px 14px 58px;margin:12px 0;background:#f4fafc;border:1px solid #dceef5;border-radius:14px}
.winter-steps li:before{counter-increment:step;content:counter(step);position:absolute;left:14px;top:14px;width:30px;height:30px;border-radius:50%;background:linear-gradient(135deg,#073b5c,#13a3c7);color:#fff;font-weight:800;display:flex;align-items:center;justify-content:center}
.winter-faq{background:#fff8ec;border:1px solid #f3dfba;border-radius:14px;padding:6px 18px}
</style>"""

def build(d):
    toc_items = [("detail-overview","Overview"),("detail-supplies","What You Need"),("detail-steps","Step-by-Step Guide"),("detail-ideas","Detailed Ideas to Try"),("detail-tips","Styling Tips"),("detail-mistakes","Common Mistakes to Avoid"),("detail-faq","Frequently Asked Questions")]
    toc = CSS + '<nav class="winter-toc" aria-label="Table of contents"><h2>Table of Contents</h2><ol>' + ''.join(f'<li><a href="#{i}">{t}</a></li>' for i,t in toc_items) + '</ol></nav>'
    steps = ''.join(f'<li><strong>{s.split(":",1)[0]}:</strong>{s.split(":",1)[1]}</li>' for s in d["steps"])
    ideas = ''.join(f'<h3>{s.split(":",1)[0]}</h3><p>{s.split(":",1)[1].strip()}</p>' for s in d["ideas"])
    faq = ''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in d["faq"])
    body = f'''<section class="winter-detail">
<h2 id="detail-overview">Overview</h2><p>{d["overview"]}</p>
<h2 id="detail-supplies">What You Need</h2><ul>{''.join(f'<li>{x}</li>' for x in d["supplies"])}</ul>
<h2 id="detail-steps">Step-by-Step Guide</h2><ol class="winter-steps">{steps}</ol>
<h2 id="detail-ideas">Detailed Ideas to Try</h2>{ideas}
<h2 id="detail-tips">Styling Tips</h2><ul>{''.join(f'<li>{x}</li>' for x in d["tips"])}</ul>
<h2 id="detail-mistakes">Common Mistakes to Avoid</h2><ul>{''.join(f'<li>{x}</li>' for x in d["mistakes"])}</ul>
<h2 id="detail-faq">Frequently Asked Questions</h2><div class="winter-faq">{faq}</div>
</section>'''
    return toc, body

for slug, data in ARTICLES.items():
    p = pathlib.Path("_site") / slug / "index.html"
    if not p.exists():
        print("missing article:", p)
        continue
    s = p.read_text(encoding="utf-8", errors="ignore")
    if "winter-toc" in s:
        print("already enriched:", p)
        continue
    toc, body = build(data)
    if "</h1>" in s:
        s = s.replace("</h1>", "</h1>\n" + toc, 1)
    else:
        s = toc + s
    m = re.search(r"<h2[^>]*>\s*More Winter Ideas", s, re.I)
    if m:
        s = s[:m.start()] + body + "\n" + s[m.start():]
    elif "</main>" in s:
        s = s.replace("</main>", body + "</main>", 1)
    else:
        s = s.replace("</body>", body + "</body>", 1)
    p.write_text(s, encoding="utf-8")
    print("enriched article:", p)


# Replace empty green/gradient article banners with the stylish winter image
for _p in pathlib.Path('_site').rglob('*.html'):
    _s = _p.read_text(encoding='utf-8', errors='ignore')
    if '<article' not in _s:
        continue
    _m = re.search(r'<div class="winter-hero".*?</svg></div>', _s, re.S)
    if not _m:
        continue
    _hero = _m.group(0)
    _s, _n1 = re.subn(r'<(div|section|figure)\b(?=[^>]*(?:banner|hero|art|thumb|cover|gradient|emoji|featured|visual|media|photo|illustration|graphic|placeholder))[^>]*>\s*<(?:div|span)\b[^>]*>\s*[^\w<]{1,8}\s*</(?:div|span)>\s*</\1>', lambda m: _hero, _s, flags=re.I)
    _s, _n2 = re.subn(r'<(div|section|figure)\b(?=[^>]*(?:banner|hero|art|thumb|cover|gradient|emoji|featured|visual|media|photo|illustration|graphic|placeholder))[^>]*>\s*(?:<span\b[^>]*>)?\s*[^\w<]{1,8}\s*(?:</span>)?\s*</\1>', lambda m: _hero, _s, flags=re.I)
    print('stylish banner replaced', _p, _n1 + _n2)
    if _n1 + _n2:
        _p.write_text(_s, encoding='utf-8')
