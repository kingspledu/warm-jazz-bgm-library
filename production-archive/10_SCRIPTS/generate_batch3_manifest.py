import json
from pathlib import Path

ROOT = Path(r"<PROJECT_ROOT>")
MANIFEST_PATH = ROOT / "10_SCRIPTS" / "batch3_manifest.json"
ASIDE_PWD = Path(r"<ASIDE_SESSIONS_DIR>\2026-12-08_7cwrBxbJmlkz8Kav")

FORBIDDEN = [
    "dialogue", "spoken", "narration", "narrator", "voice", "voices",
    "audio drama", "story", "stories", "lyrics", "vocal", "vocals", "singing", "speech"
]


def sanitize_check(tid: str, prompt: str):
    low = prompt.lower()
    for w in FORBIDDEN:
        if w in low:
            raise ValueError(f"Forbidden word '{w}' in {tid}")


def make_b3_prompt(title: str, style_tag: str, meter: str, bpm: int, key: str, instruments: str, harmony: str, arrangement: str, mood: str) -> str:
    p = (
        f'Create a 100% pure acoustic instrumental {style_tag} titled "{title}". '
        f"Time signature & Tempo: {meter}, {bpm} BPM, {key}. "
        f"Instrumentation: {instruments}. "
        f"Harmony & Mood: {harmony}; {mood}. "
        f"Arrangement: {arrangement}. "
        f"Structure: start cleanly on beat 1 with steady continuous musical energy and zero silent pauses in the first 10 seconds. Never begin with an ending cadence, fade-out, or silence gap. Pure acoustic instrumental music only."
    )
    return " ".join(p.split())


STYLE_PROFILES = {
    "WALTZ": ("acoustic jazz waltz", "genuine 3/4 jazz waltz", "Acoustic Piano; Upright Bass; Swirling Brushes", "cascading waltz arpeggios, upright bass on beat 1, graceful swaying brushes"),
    "BOSSA": ("West Coast bossa nova jazz trio", "4/4 crisp Brazilian bossa nova", "Acoustic Piano; Upright Bass; Cross-Stick Rimshot & Brushes", "syncopated bossa piano comping, bouncy two-feel upright bass, gentle rim-click cross-stick"),
    "SOLO_PIANO": ("solo acoustic jazz piano piece", "expressive 4/4 or 3/4", "Solo Acoustic Piano Only (no drums, no bass)", "pure intimate solo piano with lyrical left-hand movement and warm acoustic resonance"),
    "DUO": ("acoustic piano and upright bass duo", "relaxed 4/4", "Acoustic Piano; Upright Bass (no drums)", "intimate interplay between warm piano voicings and woody upright bass"),
    "DORIAN_VIBE": ("cool jazz vibraphone quartet", "4/4 cool mystery groove", "Vibraphone; Upright Bass; Acoustic Piano; Dry Brushed Hi-Hat", "shimmering vibraphone lead motif, nimble upright bass ostinato, crisp dry hi-hat"),
    "STRIDE_SHUFFLE": ("upbeat stride and blues-shuffle jazz trio", "4/4 energetic blues-shuffle swing", "Acoustic Piano; Upright Bass; Stick-on-Ride Jazz Drums", "jaunty stride left hand, witty staccato riffs, playful stop-time breaks with bass replies"),
    "SLOW_6_8": ("slow 6/8 acoustic jazz blues ballad", "6/8 swaying slow blues", "Acoustic Piano; Upright Bass; Soft Brushed Snare", "deep 6/8 gospel-jazz sway, soulful blue notes, tender lingering chords"),
    "UPBEAT_SWING": ("crisp upbeat West Coast swing trio", "4/4 lively medium-up swing", "Acoustic Piano; Upright Bass; Crisp Ride Cymbal & Light Sticks", "bright nimble piano lines, propulsive walking upright bass, sparkling ride cymbal"),
    "BRUSH_BALLAD": ("velvet brushed-snare jazz ballad trio", "4/4 slow ballad", "Acoustic Piano; Upright Bass; Soft Brushed Snare", "lush warm ballad chords, gentle walking bass, silky continuous snare brushes"),
}


def build_batch3():
    tracks = []

    # 1. MAIN Theme Seasonal & Mood Variations (6 tracks)
    main_b3 = [
        ("B3_MAIN_SPRING_BOSSA", "Quickstep Porch — Spring Blossom Bossa", "Full Cue", "BOSSA", 126, "G Major", "fresh major 9 and sparkling bossa turnarounds", "bright spring morning optimism"),
        ("B3_MAIN_SUMMER_SWING", "Quickstep Porch — July Boardwalk Swing", "Full Cue", "UPBEAT_SWING", 142, "C Major", "sunny major 6/9 and crisp ii-V-I swing", "carefree golden summer energy"),
        ("B3_MAIN_AUTUMN_WALTZ", "Quickstep Porch — October Leaf Waltz", "Full Cue", "WALTZ", 122, "Eb Major", "warm amber 3/4 major 7 and minor 7", "crisp swirling autumn afternoon"),
        ("B3_MAIN_WINTER_VIBE", "Quickstep Porch — Frosty Window Vibraphone", "Full Cue", "DORIAN_VIBE", 106, "F Major", "crystalline major 9 vibraphone shimmer", "cozy snowy twilight wonder"),
        ("B3_MAIN_RAINY_BALLAD", "Quickstep Porch — Rainy Evening Ballad", "Full Cue", "BRUSH_BALLAD", 72, "Bb Major", "tender major 7 and passing diminished chords", "warm indoor shelter during rain"),
        ("B3_MAIN_FINALE_STRIDE", "Quickstep Porch — Grand Encore Stride", "Full Cue", "STRIDE_SHUFFLE", 144, "F Major", "celebratory stride and blues-inflected major 6", "joyful festive ensemble curtain call"),
    ]
    for tid, name, ctype, st, bpm, key, harm, mood in main_b3:
        st_name, meter, inst, arr = STYLE_PROFILES[st]
        pr = make_b3_prompt(tid, st_name, meter, bpm, key, inst, harm, arr, mood)
        sanitize_check(tid, pr)
        tracks.append({
            "id": tid, "name": f"[B3] {name}", "category": "MAIN", "cueType": ctype, "bpm": bpm, "key": key,
            "feel": st_name.title(), "instruments": inst, "pairId": "", "mp3Path": f"main/{tid}.mp3", "prompt": pr
        })

    # 2. 10 Core Scene Categories x 25 tracks = 250 tracks (12 Full + 12 Underscore + 1 Signature Bonus each)
    cat_b3_defs = [
        ("CUE-01", "DAILY", "Daily Life", [
            ("Morning Toast Bossa", "BOSSA", 120, "F Major", "bright major 7 and gentle 6/9 bossa", "sunny breakfast table routine"),
            ("Subway Stairs Swing", "UPBEAT_SWING", 132, "Bb Major", "crisp walking ii-V-I swing", "brisk cheerful morning commute"),
            ("Flower Shop Waltz", "WALTZ", 124, "G Major", "fragrant lilting 3/4 major 9", "picking fresh bouquets downtown"),
            ("Library Window Duo", "DUO", 94, "C Major", "quiet woody bass and warm piano", "calm afternoon reading nook"),
            ("Coffee Grinder Shuffle", "STRIDE_SHUFFLE", 122, "F Major", "playful syncopated blues-tinted major", "breezy cafe morning prep"),
            ("Cloud Watching Vibe", "DORIAN_VIBE", 100, "Eb Major", "airy glowing vibraphone + piano", "easygoing sunlit afternoon drift"),
            ("Sunday Pancake Solo", "SOLO_PIANO", 86, "Bb Major", "cozy lyrical acoustic piano chords", "unhurried weekend kitchen warmth"),
            ("Bicycle Basket Bossa", "BOSSA", 118, "G Major", "breezy sunlit coastal bossa", "gliding down tree-lined avenues"),
            ("Post Office Line Waltz", "WALTZ", 116, "C Major", "charming light 3/4 neighborhood bounce", "friendly everyday town errands"),
            ("Porch Swing Ballad", "BRUSH_BALLAD", 78, "F Major", "velvet brushed snare and warm major 7", "relaxing late afternoon breeze"),
            ("Grocery Aisle Duo", "DUO", 108, "Eb Major", "nimble playful walking upright bass", "casual lighthearted shopping"),
            ("Evening Dishwash 6/8", "SLOW_6_8", 76, "C Major", "warm comforting 6/8 domestic sway", "winding down a good ordinary day"),
        ]),
        ("CUE-02", "COMEDY", "Comedy & Mischief", [
            ("Slippery Banana Stride", "STRIDE_SHUFFLE", 150, "C Major", "jaunty syncopated stride jumps", "slapstick cartoon-like tumble"),
            ("Cookie Jar Vibe", "DORIAN_VIBE", 120, "A Dorian", "sneaky staccato vibraphone + dry hi-hat", "tiptoeing toward the kitchen counter"),
            ("Dizzy Hat Trick Waltz", "WALTZ", 146, "F Major", "whirling quirky 3/4 jazz comedy", "goofy spinning mix-up"),
            ("Smooth Alibi Bossa", "BOSSA", 132, "Bb Major", "cheeky sly bossa dominant 9", "grinning through a silly excuse"),
            ("Pizzicato Prank Duo", "DUO", 138, "G Major", "witty bass pluck + crisp piano jabs", "playful harmless neighborhood prank"),
            ("Juggling Apples Solo", "SOLO_PIANO", 144, "F Major", "nimble ragtime-jazz right-hand leaps", "bubbly solo slapstick bustle"),
            ("Tangled Leash Swing", "UPBEAT_SWING", 140, "C Major", "lively bouncing ride-cymbal swing", "chaotic funny dog walk"),
            ("Mismatched Socks Shuffle", "STRIDE_SHUFFLE", 136, "G Major", "stop-time blues laughs and bass fills", "silly morning rush blunder"),
            ("Tip-Toe Hallway Vibe", "DORIAN_VIBE", 114, "D Dorian", "cheeky chromatic vibraphone motif", "hiding a surprise birthday cake"),
            ("Wobbly Ladder Waltz", "WALTZ", 134, "Bb Major", "off-beat whimsical 3/4 balance", "comic precarious DIY project"),
            ("Sneaky Grin Bossa", "BOSSA", 126, "C Major", "lighthearted mischievous syncopation", "pulling off a clever harmless trick"),
            ("Double Take Duo", "DUO", 128, "Eb Major", "punchy comic jazz turnarounds", "surprised funny reaction moment"),
        ]),
        ("CUE-03", "MELANCHOLY", "Melancholy", [
            ("Wet Pavement Solo", "SOLO_PIANO", 60, "G Minor", "stark tender minor 9 voicings", "solitary walk after a grey drizzle"),
            ("Empty Cafe Booth 6/8", "SLOW_6_8", 64, "C Minor", "deep soulful 6/8 minor blues ache", "waiting for someone who didn't come"),
            ("Grey Harbor Waltz", "WALTZ", 80, "D Minor", "weeping overcast 3/4 minor waltz", "watching distant fog over water"),
            ("Unopened Letter Duo", "DUO", 66, "E Minor", "fragile hollow minor 11 interplay", "quiet lingering regret"),
            ("Cold Radiators Vibe", "DORIAN_VIBE", 70, "A Minor", "pale shimmering minor vibraphone", "chilly quiet winter evening alone"),
            ("Long Shadow Ballad", "BRUSH_BALLAD", 62, "F Minor", "velvet brushed snare and sighing chords", "heavy wistful dusk solitude"),
            ("Broken Watch Solo", "SOLO_PIANO", 58, "D Minor", "delicate descending chromatic bass line", "quiet ache of passing time"),
            ("Missed Ferry 6/8", "SLOW_6_8", 68, "G Minor", "bluesy twilight 6/8 resignation", "standing quietly on the pier"),
            ("Wilted Bouquet Waltz", "WALTZ", 76, "A Minor", "bittersweet delicate 3/4 minor sway", "gentle fading disappointment"),
            ("Dim Hallway Duo", "DUO", 70, "C Minor", "slow solitary upright bass footsteps", "returning to a quiet apartment"),
            ("Blue Windowpane Ballad", "BRUSH_BALLAD", 66, "D Minor", "soft smoky brushed minor ballad", "quiet tearful reflection"),
            ("Soft Silver Lining Solo", "SOLO_PIANO", 68, "G Minor / Bb Major", "minor 9 warming gently into major 7", "fragile first breath of comfort"),
        ]),
        ("CUE-04", "FRIENDSHIP", "Friendship & Warmth", [
            ("Shared Umbrella Bossa", "BOSSA", 112, "G Major", "warm affectionate bossa major 9", "laughing together under summer rain"),
            ("Bonfire Marshmallow 6/8", "SLOW_6_8", 76, "C Major", "glowing soulful 6/8 gospel-jazz", "cozy evening warmth with best friends"),
            ("Porch Laughter Waltz", "WALTZ", 120, "F Major", "buoyant affectionate 3/4 sway", "easygoing joyful gathering"),
            ("Old Friends Diner Duo", "DUO", 88, "Bb Major", "warm conversational piano-bass groove", "catching up over coffee refills"),
            ("Firefly Porch Vibe", "DORIAN_VIBE", 96, "F Major", "golden glowing vibraphone harmony", "peaceful summer twilight together"),
            ("Warm Blanket Ballad", "BRUSH_BALLAD", 74, "Eb Major", "velvet comforting major 6/9 ballad", "gentle reassuring care"),
            ("High Five Swing", "UPBEAT_SWING", 124, "C Major", "bright encouraging classic swing", "cheering each other on"),
            ("Homemade Soup Solo", "SOLO_PIANO", 78, "G Major", "sincere heartfelt acoustic chords", "quiet thoughtful kindness"),
            ("Bike Ride Together Bossa", "BOSSA", 118, "F Major", "sunny joyful syncopated bossa", "breezy afternoon camaraderie"),
            ("Birthday Toast Waltz", "WALTZ", 114, "Bb Major", "festive warm swirling 3/4", "celebrating a dear friend"),
            ("Side by Side 6/8", "SLOW_6_8", 72, "Eb Major", "tender loyal 6/8 embrace", "quiet deep trust"),
            ("Sunny Teasing Shuffle", "STRIDE_SHUFFLE", 124, "G Major", "playful affectionate blues-shuffle", "good-natured friendly banter"),
        ]),
        ("CUE-05", "CURIOSITY", "Curiosity & Mystery", [
            ("Dusty Blueprint Vibe", "DORIAN_VIBE", 110, "G Dorian", "crisp detective vibraphone ostinato", "examining a mysterious old map"),
            ("Secret Garden Waltz", "WALTZ", 114, "D Dorian", "intriguing whimsical 3/4 mystery", "pushing open an ivy-covered gate"),
            ("Whispering Clock Duo", "DUO", 102, "A Dorian", "ticking upright bass + sparse piano", "following a quiet puzzling clue"),
            ("Velvet Alley Bossa", "BOSSA", 116, "D Minor / Dorian", "cool sleek spy-flavored bossa", "curious twilight investigation"),
            ("Brass Telescope Vibe", "DORIAN_VIBE", 104, "C Dorian", "shimmering inquisitive vibraphone", "spotting something unusual far away"),
            ("Riddle Box Solo", "SOLO_PIANO", 108, "E Minor", "clever repeating contrapuntal motif", "piecing together a wooden puzzle"),
            ("Chalk Clues Shuffle", "STRIDE_SHUFFLE", 120, "D Minor", "sly blues-shuffle sleuth bounce", "connecting quirky neighborhood clues"),
            ("Hidden Drawer Duo", "DUO", 96, "G Dorian", "playful chromatic piano-bass intrigue", "finding a forgotten brass key"),
            ("Moonlit Rooftop Waltz", "WALTZ", 106, "C Dorian", "mysterious floating 3/4 cool jazz", "curious harmless nighttime wonder"),
            ("Prism Light Vibe", "DORIAN_VIBE", 100, "F Dorian", "sparkling glassy vibraphone + hi-hat", "fascinated playful discovery"),
            ("Notebook Sketch Swing", "UPBEAT_SWING", 122, "G Minor / Bb Major", "nimble inquisitive West Coast swing", "racing to test a clever hunch"),
            ("Eureka Smile Bossa", "BOSSA", 120, "G Major", "bright sunny resolving bossa", "delighted sudden breakthrough"),
        ]),
        ("CUE-06", "NOSTALGIA", "Nostalgia", [
            ("Music Box Waltz", "WALTZ", 110, "F Major", "sparkling delicate 3/4 nostalgia", "winding up a childhood keepsake"),
            ("August Porch 6/8", "SLOW_6_8", 70, "C Major", "warm golden bittersweet 6/8", "remembering endless summer dusk"),
            ("Faded Postcard Solo", "SOLO_PIANO", 66, "Bb Major / G Minor", "tender lyrical rubato harmony", "reading an old family postcard"),
            ("Vintage Pier Bossa", "BOSSA", 104, "Eb Major", "dreamy retro sunlit coastal bossa", "warm memory of a seaside holiday"),
            ("Glass Marbles Vibe", "DORIAN_VIBE", 88, "C Major", "shimmering innocent vibraphone glow", "remembering backyard childhood games"),
            ("Cedar Closet Duo", "DUO", 78, "G Major", "woody upright bass and warm piano", "finding an old woolen sweater"),
            ("Autumn Fair Waltz", "WALTZ", 106, "Bb Major", "bittersweet turning 3/4 golden hour", "last ride on the Ferris wheel"),
            ("Velvet Record Ballad", "BRUSH_BALLAD", 72, "F Major", "classic warm brushed-snare ballad", "spinning an old vinyl record"),
            ("Schoolyard Bell Solo", "SOLO_PIANO", 82, "Eb Major", "wistful affectionate melody", "fond echo of younger days"),
            ("Train Window 6/8", "SLOW_6_8", 74, "Bb Major", "swaying warm 6/8 reminiscence", "watching hometown hills roll by"),
            ("Golden Locket Vibe", "DORIAN_VIBE", 84, "F Major", "delicate glowing vibraphone chime", "cherished quiet family memory"),
            ("Back Home Ballad", "BRUSH_BALLAD", 76, "C Major", "deeply comforting major 9 resolution", "standing on the familiar front steps"),
        ]),
        ("CUE-07", "AWKWARD", "Awkward Moment", [
            ("Squeaky Chair Duo", "DUO", 92, "F Major", "dry comic pauses with bass plucks", "painfully funny quiet room"),
            ("Wrong Name Bossa", "BOSSA", 106, "C Major", "hesitant polite rim-click bossa", "smiling through a social slip-up"),
            ("Tangled Scarf Waltz", "WALTZ", 114, "G Major", "quirky halting 3/4 jazz hiccups", "cute clumsy winter fumble"),
            ("Spilled Sugar Vibe", "DORIAN_VIBE", 100, "Bb Major", "witty dry vibraphone + crisp hi-hat", "awkwardly brushing crumbs off the table"),
            ("Awkward Cough Solo", "SOLO_PIANO", 86, "C Major", "sparse quirky off-beat piano chords", "stalling for something clever to say"),
            ("Elevator Smalltalk Shuffle", "STRIDE_SHUFFLE", 112, "F Major", "stop-and-go humorous shuffle breaks", "standing stiffly with an acquaintance"),
            ("Two Left Feet Duo", "DUO", 98, "G Major", "playful stumbling jazz cadence", "doing the hallway sidestep dance"),
            ("Blank Stare Vibe", "DORIAN_VIBE", 94, "E Dorian", "puzzled short vibraphone punctuation", "hearing a wildly unexpected remark"),
            ("Stiff Wave Bossa", "BOSSA", 102, "Bb Major", "charmingly rigid syncopated bossa", "waving at someone waving behind you"),
            ("Lost Train of Thought Solo", "SOLO_PIANO", 80, "G Major", "unfinished quizzical piano turnaround", "forgetting why you walked in"),
            ("Squeaky Shoes Waltz", "WALTZ", 116, "C Major", "lighthearted comic 3/4 tiptoe", "walking across a silent wooden floor"),
            ("Laughing It Off Swing", "UPBEAT_SWING", 118, "F Major", "breezy smiling jazz recovery", "turning embarrassment into a grin"),
        ]),
        ("CUE-08", "ADVENTURE", "Adventure", [
            ("Cliffside Highway Bossa", "BOSSA", 134, "C Major", "exhilarating sunlit coastal bossa", "cruising down a sunny scenic road"),
            ("Steam Train Swing", "UPBEAT_SWING", 146, "G Major", "propulsive sparkling ride-cymbal swing", "exciting departure to a new town"),
            ("Kite Flying Waltz", "WALTZ", 140, "F Major", "soaring breezy 3/4 jazz waltz", "chasing a bright kite over a meadow"),
            ("Treasure Map Vibe", "DORIAN_VIBE", 126, "Bb Major", "sparkling spirited vibraphone swing", "following an exciting backyard trail"),
            ("River Raft Shuffle", "STRIDE_SHUFFLE", 138, "C Major", "buoyant spirited blues-shuffle", "splashing joyfully down a sunny creek"),
            ("Early Trailhead Duo", "DUO", 122, "F Major", "eager forward-striding upright bass", "crisp morning outdoor start"),
            ("Sailboat Wind Bossa", "BOSSA", 128, "G Major", "bright sparkling maritime bossa", "skimming across bright blue waves"),
            ("Downhill Coast Swing", "UPBEAT_SWING", 148, "Bb Major", "nimble joyful stick-on-ride swing", "coasting fast with wind in your hair"),
            ("Treehouse Lookout Waltz", "WALTZ", 132, "Eb Major", "whimsical triumphant 3/4 climb", "spotting the whole valley from above"),
            ("Lighthouse Cove Vibe", "DORIAN_VIBE", 124, "C Major", "bright curious vibraphone motif", "exploring tide pools at low tide"),
            ("Picnic Expedition Shuffle", "STRIDE_SHUFFLE", 136, "G Major", "optimistic jaunty stride bounce", "heading out on a sunny weekend quest"),
            ("Golden Horizon Swing", "UPBEAT_SWING", 134, "F Major", "triumphant radiant West Coast trio", "arriving at a breathtaking view"),
        ]),
        ("CUE-09", "REFLECTION", "Quiet Reflection", [
            ("First Light Solo", "SOLO_PIANO", 58, "C Major", "pure crystalline sparse major 7", "peaceful sunrise stillness"),
            ("Rain on Roof Duo", "DUO", 62, "F Major", "hushed warm piano + gentle bass notes", "cozy quiet indoor contemplation"),
            ("Moonbeam Pond Vibe", "DORIAN_VIBE", 66, "Bb Major", "soft floating translucent vibraphone", "serene midnight calm"),
            ("Slow Harbor 6/8", "SLOW_6_8", 60, "G Major", "unhurried swaying 6/8 hush", "deep peaceful exhale"),
            ("Paper Boat Waltz", "WALTZ", 74, "Eb Major", "ultra-delicate slow 3/4 lullaby", "gentle drifting evening thoughts"),
            ("Velvet Dusk Ballad", "BRUSH_BALLAD", 64, "F Major", "silky hushed brushed-snare ballad", "quiet gratitude at twilight"),
            ("Winter Tea Solo", "SOLO_PIANO", 60, "Bb Major", "fragile wide-spaced acoustic chords", "still snowy afternoon peace"),
            ("Quiet Library Duo", "DUO", 66, "C Major", "calm warm middle-register voicings", "focused tranquil reflection"),
            ("Distant Chime Vibe", "DORIAN_VIBE", 68, "G Major", "dreamy glowing vibraphone stillness", "hopeful serene daydream"),
            ("Candle Glow 6/8", "SLOW_6_8", 62, "F Major", "tender comforting 6/8 hush", "letting the day's worries melt"),
            ("Deep Breath Ballad", "BRUSH_BALLAD", 66, "Bb Major", "warm steady reassuring ballad", "calm inner clarity"),
            ("Clear Morning Solo", "SOLO_PIANO", 64, "G Major", "pure lingering major 6/9 decay", "peaceful fresh perspective"),
        ]),
        ("CUE-10", "CLOSING", "Closing & Resolution", [
            ("Starry Night Waltz", "WALTZ", 90, "Bb Major", "tender sweeping 3/4 closing waltz", "warm peaceful episode finale"),
            ("Sunset Credits Bossa", "BOSSA", 110, "F Major", "smiling relaxed twilight bossa", "breezy feel-good end credits"),
            ("Fireside Resolve 6/8", "SLOW_6_8", 72, "C Major", "soulful glowing 6/8 resolution", "heartfelt satisfying wrap-up"),
            ("Bedtime Chimes Solo", "SOLO_PIANO", 64, "F Major", "sweet simple tender solo melody", "gentle smiling goodnight"),
            ("Lantern Walk Vibe", "DORIAN_VIBE", 82, "G Major", "magical shimmering vibraphone outro", "warm lingering afterglow"),
            ("Front Gate Duo", "DUO", 80, "Bb Major", "intimate warm piano-bass farewell", "quiet affectionate goodbye"),
            ("Happy Encore Swing", "UPBEAT_SWING", 124, "C Major", "cheerful classic upbeat outro", "bright upbeat season wrap"),
            ("Moonlit Stroll Bossa", "BOSSA", 102, "G Major", "gentle velvet evening bossa", "contented walk under streetlights"),
            ("Velvet Goodnight Ballad", "BRUSH_BALLAD", 70, "Eb Major", "silky warm brushed closing ballad", "cozy comforting closure"),
            ("Tomorrow Sun Waltz", "WALTZ", 96, "C Major", "hopeful bright 3/4 turnaround", "warm promise of a new day"),
            ("Warm Embrace 6/8", "SLOW_6_8", 76, "Bb Major", "affectionate glowing 6/8 goodbye", "bittersweet happy smile"),
            ("Final Bow Stride", "STRIDE_SHUFFLE", 128, "G Major", "jaunty celebratory trio bow", "charming upbeat curtain call"),
        ]),
    ]

    for cat_code, slug, cat_label, items in cat_b3_defs:
        folder = cat_code.lower()
        for idx, (sub_name, st, bpm, key, harm, mood) in enumerate(items, start=1):
            fid = f"B3_{cat_code.replace('-', '_')}_{slug}_{idx:02d}_FULL"
            uid = f"B3_{cat_code.replace('-', '_')}_{slug}_{idx:02d}_UND"
            st_name, meter, inst, arr = STYLE_PROFILES[st]
            pr_f = make_b3_prompt(fid, st_name, meter, bpm, key, inst, harm, arr, mood)
            sanitize_check(fid, pr_f)
            tracks.append({
                "id": fid, "name": f"[B3] {cat_code} {sub_name} (Full)", "category": cat_code, "cueType": "Full Cue",
                "bpm": bpm, "key": key, "feel": f"{st_name.title()} — {sub_name}", "instruments": inst,
                "pairId": uid, "mp3Path": f"{folder}/{fid}.mp3", "prompt": pr_f
            })

            pr_u = make_b3_prompt(
                uid, f"minimalist low-density {st_name}", meter, bpm, key, inst, harm,
                f"stripped-down sparse accompaniment version of {arr}, middle-register chords, wide open breathing space, restrained dynamics",
                f"subtle low-density {mood}"
            )
            sanitize_check(uid, pr_u)
            tracks.append({
                "id": uid, "name": f"[B3] {cat_code} {sub_name} (Underscore)", "category": cat_code, "cueType": "Underscore",
                "bpm": bpm, "key": key, "feel": f"Underscore {st_name.title()}", "instruments": inst,
                "pairId": fid, "mp3Path": f"{folder}/{uid}.mp3", "prompt": pr_u
            })

        # 1 Signature Bonus per category -> exact 25 per category (250 total!)
        bonus_styles = {
            "CUE-01": ("BOSSA", 120, "C Major"),
            "CUE-02": ("STRIDE_SHUFFLE", 142, "Bb Major"),
            "CUE-03": ("BRUSH_BALLAD", 64, "D Minor"),
            "CUE-04": ("WALTZ", 116, "F Major"),
            "CUE-05": ("DORIAN_VIBE", 108, "G Dorian"),
            "CUE-06": ("SLOW_6_8", 72, "Eb Major"),
            "CUE-07": ("DUO", 100, "G Major"),
            "CUE-08": ("UPBEAT_SWING", 140, "F Major"),
            "CUE-09": ("SOLO_PIANO", 62, "Bb Major"),
            "CUE-10": ("BRUSH_BALLAD", 72, "C Major"),
        }
        st_b, bpm_b, key_b = bonus_styles[cat_code]
        bid = f"B3_{cat_code.replace('-', '_')}_{slug}_BONUS"
        st_name, meter, inst, arr = STYLE_PROFILES[st_b]
        pr_b = make_b3_prompt(bid, st_name, meter, bpm_b, key_b, inst, f"signature expressive {key_b} jazz harmony", arr, f"flagship {cat_label.lower()} spotlight")
        sanitize_check(bid, pr_b)
        tracks.append({
            "id": bid, "name": f"[B3] {cat_code} {cat_label} — Signature {st_name.title()}", "category": cat_code, "cueType": "Full Cue",
            "bpm": bpm_b, "key": key_b, "feel": st_name.title(), "instruments": inst,
            "pairId": "", "mp3Path": f"{folder}/{bid}.mp3", "prompt": pr_b
        })

    # 3. Character Motifs B3 (24 tracks: 6 archetypes x 4 distinct seasonal/emotional styles)
    char_b3 = [
        ("CURIOUS", "Curious Explorer", [("BOSSA", 126, "G Major"), ("WALTZ", 134, "C Major"), ("DORIAN_VIBE", 114, "A Dorian"), ("STRIDE_SHUFFLE", 138, "F Major")]),
        ("SHY", "Shy Dreamer", [("BRUSH_BALLAD", 68, "Eb Major"), ("SOLO_PIANO", 64, "G Major"), ("WALTZ", 94, "Bb Major"), ("DUO", 80, "C Major")]),
        ("PLAYFUL", "Quirky Trickster", [("STRIDE_SHUFFLE", 148, "C Major"), ("UPBEAT_SWING", 140, "G Major"), ("DORIAN_VIBE", 120, "D Dorian"), ("BOSSA", 130, "F Major")]),
        ("HELPER", "Warm Confidant", [("SLOW_6_8", 74, "C Major"), ("BRUSH_BALLAD", 72, "F Major"), ("BOSSA", 112, "G Major"), ("WALTZ", 110, "Bb Major")]),
        ("THINKER", "Earnest Thinker", [("SOLO_PIANO", 60, "G Minor"), ("BRUSH_BALLAD", 66, "D Minor"), ("DORIAN_VIBE", 98, "C Dorian"), ("SLOW_6_8", 68, "E Minor")]),
        ("ENSEMBLE", "Circle of Friends", [("UPBEAT_SWING", 136, "G Major"), ("BOSSA", 122, "F Major"), ("WALTZ", 126, "Bb Major"), ("STRIDE_SHUFFLE", 134, "C Major")]),
    ]
    for acode, alabel, variants in char_b3:
        for vidx, (st, bpm, key) in enumerate(variants, start=1):
            tid = f"B3_CHAR_{acode}_V{vidx}"
            st_name, meter, inst, arr = STYLE_PROFILES[st]
            pr = make_b3_prompt(tid, st_name, meter, bpm, key, inst, f"character-driven {key} jazz harmony", arr, f"{alabel.lower()} season-3 motif in {st_name}")
            sanitize_check(tid, pr)
            tracks.append({
                "id": tid, "name": f"[B3] CHAR {alabel} — {st_name.title()}", "category": "CHAR", "cueType": "Full Cue",
                "bpm": bpm, "key": key, "feel": st_name.title(), "instruments": inst,
                "pairId": "", "mp3Path": f"char/{tid}.mp3", "prompt": pr
            })

    # 4. Transitions & Stingers B3 (20 tracks)
    trns_b3 = [
        ("SPRING_BOSSA", "Spring Bossa Bridge", "BOSSA", 126, "G Major"),
        ("LEAF_WALTZ", "Autumn Leaf Waltz Tag", "WALTZ", 122, "Eb Major"),
        ("SLEUTH_VIBE", "Mystery Vibraphone Ping", "DORIAN_VIBE", 112, "A Dorian"),
        ("COMIC_STRIDE", "Slapstick Stride Tag", "STRIDE_SHUFFLE", 146, "C Major"),
        ("MIST_SOLO", "Solo Piano Mist Chord", "SOLO_PIANO", 62, "G Minor"),
        ("HEARTH_6_8", "Warm 6/8 Blues Cadence", "SLOW_6_8", 74, "C Major"),
        ("BASS_WINK", "Upright Bass Wink Tag", "DUO", 118, "F Major"),
        ("EXPRESS_SWING", "Express Ride Cymbal Bumper", "UPBEAT_SWING", 142, "Bb Major"),
        ("VELVET_BRUSH", "Velvet Brush Turnaround", "BRUSH_BALLAD", 72, "F Major"),
        ("PATIO_BOSSA", "Patio Rimshot Transition", "BOSSA", 118, "C Major"),
        ("CAROUSEL_TAG", "Carousel 3/4 Spin Tag", "WALTZ", 132, "F Major"),
        ("CLUE_CHIME", "Secret Clue Vibraphone", "DORIAN_VIBE", 106, "G Dorian"),
        ("SHUFFLE_GRIN", "Playful Shuffle Grin", "STRIDE_SHUFFLE", 138, "G Major"),
        ("DEW_SOLO", "Morning Dew Solo Cadence", "SOLO_PIANO", 64, "C Major"),
        ("TWILIGHT_6_8", "Twilight 6/8 Sway Tag", "SLOW_6_8", 70, "Eb Major"),
        ("DUO_CHUCKLE", "Piano-Bass Chuckle Tag", "DUO", 112, "G Major"),
        ("SUNNY_STING", "Sunny Swing Scene Bumper", "UPBEAT_SWING", 136, "F Major"),
        ("SILK_CADENCE", "Silky Ballad Resolve", "BRUSH_BALLAD", 68, "Bb Major"),
        ("HARBOR_WALTZ", "Harbor Breeze Waltz Tag", "WALTZ", 114, "G Major"),
        ("ENCORE_BOW", "Festival Trio Curtain Bow", "STRIDE_SHUFFLE", 140, "F Major"),
    ]
    for tcode, tlabel, st, bpm, key in trns_b3:
        tid = f"B3_TRNS_{tcode}"
        st_name, meter, inst, arr = STYLE_PROFILES[st]
        pr = make_b3_prompt(tid, f"concise {st_name} transition", meter, bpm, key, inst, f"crisp {key} jazz turnaround", f"punchy transitional cadence featuring {arr}", tlabel.lower())
        sanitize_check(tid, pr)
        tracks.append({
            "id": tid, "name": f"[B3] TRNS {tlabel}", "category": "TRNS", "cueType": "Stinger",
            "bpm": bpm, "key": key, "feel": st_name.title(), "instruments": inst,
            "pairId": "", "mp3Path": f"trns/{tid}.mp3", "prompt": pr
        })

    assert len(tracks) == 300, f"Expected 300 Batch 3 tracks, got {len(tracks)}"
    for i, t in enumerate(tracks):
        t["audioRepo"] = "warm-jazz-bgm-audio-4" if i < 150 else "warm-jazz-bgm-audio-5"

    MANIFEST_PATH.write_text(json.dumps(tracks, ensure_ascii=False, indent=2), encoding="utf-8")
    if ASIDE_PWD.exists():
        (ASIDE_PWD / "batch3_manifest.json").write_text(json.dumps(tracks, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"Batch 3 Manifest generated: {len(tracks)} total. Repo split: 150 -> audio-4, 150 -> audio-5. All sanitized!")


if __name__ == "__main__":
    build_batch3()
