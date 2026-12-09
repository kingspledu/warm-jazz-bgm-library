import json
from pathlib import Path

ROOT = Path(r"<PROJECT_ROOT>")
MANIFEST_PATH = ROOT / "10_SCRIPTS" / "batch4_manifest.json"

FORBIDDEN = [
    "dialogue", "spoken", "narration", "narrator", "voice", "voices",
    "audio drama", "story", "stories", "lyrics", "vocal", "vocals", "singing", "speech"
]


def sanitize_check(tid: str, prompt: str):
    low = prompt.lower()
    for w in FORBIDDEN:
        if w in low:
            raise ValueError(f"Forbidden word '{w}' in {tid}")


def make_b4_prompt(title: str, style_tag: str, meter: str, bpm: int, key: str, instruments: str, harmony: str, arrangement: str, mood: str) -> str:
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


def build_batch4():
    tracks = []

    # 1. MAIN Theme Grand Finale Variations (6 tracks)
    main_b4 = [
        ("B4_MAIN_GOLDEN_WALTZ", "Quickstep Porch — Golden Hour Waltz", "Full Cue", "WALTZ", 128, "F Major", "radiant major 9 and lush 3/4 turnarounds", "warm sunset finale elegance"),
        ("B4_MAIN_HARBOR_BOSSA", "Quickstep Porch — Harbor Breeze Bossa", "Full Cue", "BOSSA", 124, "C Major", "breezy sunlit major 7 bossa chords", "joyful seaside holiday feel"),
        ("B4_MAIN_STARLIGHT_SOLO", "Quickstep Porch — Starlight Solo Encore", "Full Cue", "SOLO_PIANO", 72, "Bb Major", "intimate crystalline major 6/9 voicings", "peaceful late-evening solo reprise"),
        ("B4_MAIN_MIDNIGHT_VIBE", "Quickstep Porch — Midnight Vibraphone Glow", "Full Cue", "DORIAN_VIBE", 102, "Eb Major", "shimmering lydian-tinged major 9", "magical twinkling night town"),
        ("B4_MAIN_VELVET_BALLAD", "Quickstep Porch — Velvet Reunion Ballad", "Full Cue", "BRUSH_BALLAD", 70, "F Major", "deep affectionate brushed ballad harmony", "heartfelt emotional milestone"),
        ("B4_MAIN_GRAND_SWING", "Quickstep Porch — Grand Finale Swing", "Full Cue", "UPBEAT_SWING", 146, "F Major", "triumphant sparkling ii-V-I swing", "exuberant celebratory series finale"),
    ]
    for tid, name, ctype, st, bpm, key, harm, mood in main_b4:
        st_name, meter, inst, arr = STYLE_PROFILES[st]
        pr = make_b4_prompt(tid, st_name, meter, bpm, key, inst, harm, arr, mood)
        sanitize_check(tid, pr)
        tracks.append({
            "id": tid, "name": f"[B4] {name}", "category": "MAIN", "cueType": ctype, "bpm": bpm, "key": key,
            "feel": st_name.title(), "instruments": inst, "pairId": "", "mp3Path": f"main/{tid}.mp3", "prompt": pr
        })

    # 2. 10 Core Scene Categories x 25 tracks = 250 tracks (12 Full + 12 Underscore + 1 Signature Bonus each)
    cat_b4_defs = [
        ("CUE-01", "DAILY", "Daily Life", [
            ("Fresh Croissant Bossa", "BOSSA", 122, "G Major", "crisp sunny major 7 bossa", "warm bakery morning sidewalk"),
            ("Tram Bell Swing", "UPBEAT_SWING", 134, "C Major", "nimble joyful walking swing", "breezy downtown morning ride"),
            ("Windowbox Flowers Waltz", "WALTZ", 120, "F Major", "graceful bright 3/4 major 9", "watering morning balcony plants"),
            ("Corner Bookstore Duo", "DUO", 92, "Bb Major", "warm woody upright bass + piano", "quiet unhurried afternoon browse"),
            ("Broomstick Shuffle", "STRIDE_SHUFFLE", 124, "C Major", "cheerful light blues-tinted stride", "whistling-free happy tidy-up"),
            ("Sunbeam Dust Vibe", "DORIAN_VIBE", 102, "F Major", "airy glowing vibraphone sparkle", "lazy golden living room afternoon"),
            ("Notebook Sketch Solo", "SOLO_PIANO", 84, "G Major", "tender sunlit acoustic melody", "doodling peacefully by a window"),
            ("Ice Cream Cart Bossa", "BOSSA", 118, "Eb Major", "playful breezy coastal bossa", "strolling past a sunny park stand"),
            ("Rainy Umbrellas Waltz", "WALTZ", 114, "Bb Major", "cozy swaying 3/4 jazz", "walking lightly through spring drizzle"),
            ("Warm Kettle Ballad", "BRUSH_BALLAD", 76, "C Major", "silky brushed snare comfort", "steeping evening herbal tea"),
            ("Neighborhood Bench Duo", "DUO", 104, "F Major", "easygoing friendly walking bass", "watching passersby in the square"),
            ("Golden Porch 6/8", "SLOW_6_8", 74, "G Major", "warm golden 6/8 sway", "peaceful end of an ordinary day"),
        ]),
        ("CUE-02", "COMEDY", "Comedy & Mischief", [
            ("Roller Skate Stride", "STRIDE_SHUFFLE", 152, "Bb Major", "jaunty exuberant stride leaps", "wildly funny wobbly skate glide"),
            ("Sneaky Cat Vibe", "DORIAN_VIBE", 118, "G Dorian", "playful chromatic vibraphone tiptoe", "mischievous feline stealth"),
            ("Spinning Stool Waltz", "WALTZ", 144, "C Major", "dizzy comic 3/4 jazz swirl", "goofy playful diner silliness"),
            ("Tall Tale Bossa", "BOSSA", 130, "G Major", "cheeky sly dominant 9 bossa", "exaggerating a harmless fish catch"),
            ("Bass Bounce Duo", "DUO", 136, "F Major", "punchy pizzicato bass + staccato piano", "playful teasing back-and-forth"),
            ("Popping Corks Solo", "SOLO_PIANO", 142, "Bb Major", "bubbly ragtime-jazz right-hand hops", "joyful solo kitchen comedy"),
            ("Runaway Hat Swing", "UPBEAT_SWING", 144, "F Major", "lively breezy ride-cymbal chase", "chasing a hat in the wind"),
            ("Pancake Flip Shuffle", "STRIDE_SHUFFLE", 138, "C Major", "witty stop-time blues breaks", "hilarious breakfast acrobatics"),
            ("Hidden Present Vibe", "DORIAN_VIBE", 116, "E Dorian", "dry rimshot + quirky vibe pings", "stashing a surprise gift fast"),
            ("Bumpy Wagon Waltz", "WALTZ", 136, "G Major", "off-kilter whimsical 3/4 bounce", "clumsy cheerful backyard haul"),
            ("Winking Bossa", "BOSSA", 128, "F Major", "lighthearted cheeky syncopation", "getting away with a tiny prank"),
            ("Surprise Splash Duo", "DUO", 132, "C Major", "crisp witty jazz punchlines", "playful garden hose mishap"),
        ]),
        ("CUE-03", "MELANCHOLY", "Melancholy", [
            ("Rainy Platform Solo", "SOLO_PIANO", 58, "D Minor", "stark delicate minor 9 resonance", "watching a departing evening train"),
            ("Cold Coffee 6/8", "SLOW_6_8", 64, "A Minor", "aching 6/8 minor blues sway", "quiet lonely table for one"),
            ("Misty Pier Waltz", "WALTZ", 78, "C Minor", "weeping tender 3/4 minor waltz", "fog drifting over quiet boats"),
            ("Quiet Stairwell Duo", "DUO", 66, "G Minor", "sparse hollow minor 11 voicings", "slow thoughtful evening climb"),
            ("Pale Moon Vibe", "DORIAN_VIBE", 68, "D Minor", "fragile glassy minor vibraphone", "cool quiet blue twilight"),
            ("Velvet Rain Ballad", "BRUSH_BALLAD", 62, "E Minor", "soft smoky brushed minor ballad", "gentle tearful indoor stillness"),
            ("Faded Ticket Solo", "SOLO_PIANO", 60, "C Minor", "descending chromatic bass sigh", "holding onto a bittersweet memory"),
            ("Empty Park 6/8", "SLOW_6_8", 66, "D Minor", "soulful twilight 6/8 blues lament", "walking past empty swings"),
            ("November Wind Waltz", "WALTZ", 76, "G Minor", "overcast bittersweet 3/4 sway", "leaves blowing across a quiet lane"),
            ("Long Hallway Duo", "DUO", 68, "A Minor", "heavy slow upright bass steps", "quiet solitary evening reflection"),
            ("Grey Window Ballad", "BRUSH_BALLAD", 64, "C Minor", "velvet tender minor 9 decay", "hushed wistful rainy dusk"),
            ("Warm Dawn Break Solo", "SOLO_PIANO", 66, "D Minor / F Major", "minor 7 gently blooming into major 6", "quiet hope returning at sunrise"),
        ]),
        ("CUE-04", "FRIENDSHIP", "Friendship & Warmth", [
            ("Porch Lemonade Bossa", "BOSSA", 116, "C Major", "sunny warm bossa major 9", "sharing laughs on a summer porch"),
            ("Campfire Glow 6/8", "SLOW_6_8", 74, "F Major", "soulful glowing 6/8 gospel-jazz", "cozy circle of close friends"),
            ("Sunday Reunion Waltz", "WALTZ", 118, "Bb Major", "sweeping affectionate 3/4 sway", "happy welcoming embrace"),
            ("Late Diner Booth Duo", "DUO", 86, "G Major", "intimate warm piano-bass groove", "unhurried midnight pie and coffee"),
            ("Lantern Garden Vibe", "DORIAN_VIBE", 94, "Eb Major", "golden glowing vibraphone warmth", "evening backyard celebration"),
            ("Shoulder to Lean Ballad", "BRUSH_BALLAD", 72, "Bb Major", "velvet comforting major 6/9", "gentle steadfast reassurance"),
            ("Team Victory Swing", "UPBEAT_SWING", 126, "F Major", "bright celebratory classic swing", "cheering a friend's big day"),
            ("Warm Muffins Solo", "SOLO_PIANO", 76, "C Major", "sincere tender acoustic harmony", "thoughtful quiet kindness"),
            ("Boardwalk Stroll Bossa", "BOSSA", 114, "G Major", "breezy smiling coastal bossa", "walking side by side at dusk"),
            ("Toast to Us Waltz", "WALTZ", 112, "Eb Major", "warm festive swirling 3/4", "raising glasses to lasting bonds"),
            ("Old Promise 6/8", "SLOW_6_8", 72, "Bb Major", "deep heartfelt 6/8 warmth", "loyal quiet understanding"),
            ("Friendly Ribbing Shuffle", "STRIDE_SHUFFLE", 122, "F Major", "warm playful blues-shuffle grin", "affectionate lighthearted humor"),
        ]),
        ("CUE-05", "CURIOSITY", "Curiosity & Mystery", [
            ("Brass Compass Vibe", "DORIAN_VIBE", 112, "E Dorian", "sleek detective vibraphone motif", "tracing a mysterious trail"),
            ("Hidden Staircase Waltz", "WALTZ", 116, "G Dorian", "whimsical mysterious 3/4 tiptoe", "climbing to a forgotten loft"),
            ("Pocket Watch Duo", "DUO", 104, "D Dorian", "ticking upright bass + dry piano", "inspecting an antique riddle"),
            ("Midnight Lantern Bossa", "BOSSA", 114, "A Minor / Dorian", "cool nocturnal spy bossa nova", "curious twilight sleuthing"),
            ("Secret Bookcase Vibe", "DORIAN_VIBE", 102, "G Dorian", "shimmering intriguing vibraphone", "finding a hidden latch"),
            ("Cipher Notes Solo", "SOLO_PIANO", 110, "C Minor", "clever contrapuntal ostinato", "decoding a playful puzzle"),
            ("Muddy Bootprints Shuffle", "STRIDE_SHUFFLE", 118, "A Minor", "sneaky blues-shuffle sleuth groove", "following silly mystery clues"),
            ("Old Keyring Duo", "DUO", 98, "E Dorian", "sparse intriguing chromatic chords", "trying keys on a wooden chest"),
            ("Observatory Dome Waltz", "WALTZ", 108, "D Dorian", "wondrous curious 3/4 shimmer", "gazing through brass lenses"),
            ("Glass Prism Vibe", "DORIAN_VIBE", 106, "C Dorian", "sparkling dry hi-hat + vibe pings", "delighted curious discovery"),
            ("Clever Hunch Swing", "UPBEAT_SWING", 124, "D Minor / F Major", "nimble inquisitive swing lines", "connecting all the dots"),
            ("Mystery Solved Bossa", "BOSSA", 120, "C Major", "bright triumphant bossa resolve", "smiling proud breakthrough"),
        ]),
        ("CUE-06", "NOSTALGIA", "Nostalgia", [
            ("Old Carousel Waltz", "WALTZ", 112, "G Major", "wondrous nostalgic 3/4 cascade", "fond memory of town fairs"),
            ("Summer Screen Door 6/8", "SLOW_6_8", 72, "F Major", "warm golden bittersweet 6/8", "long childhood August evenings"),
            ("Pressed Leaf Solo", "SOLO_PIANO", 68, "C Major / A Minor", "tender rubato major/minor sway", "finding an autumn leaf in a book"),
            ("Postcard Bay Bossa", "BOSSA", 104, "Bb Major", "dreamy vintage sunlit bossa", "distant warm seaside summer"),
            ("Tin Kaleidoscope Vibe", "DORIAN_VIBE", 88, "F Major", "sparkling innocent vibraphone", "magical childhood wonder"),
            ("Wooden Radio Duo", "DUO", 78, "Eb Major", "cozy woody bass and warm piano", "listening by the living room lamp"),
            ("Harvest Moon Waltz", "WALTZ", 106, "C Major", "bittersweet turning 3/4 glow", "golden autumn evening memory"),
            ("Old Sweater Ballad", "BRUSH_BALLAD", 70, "G Major", "velvet classic brushed ballad", "warm familiar scent of home"),
            ("Tree Swing Solo", "SOLO_PIANO", 82, "F Major", "innocent lyrical acoustic melody", "carefree backyard childhood"),
            ("Hometown Station 6/8", "SLOW_6_8", 74, "C Major", "swaying warm 6/8 reminiscence", "stepping back onto familiar ground"),
            ("Silver Pocketwatch Vibe", "DORIAN_VIBE", 86, "Bb Major", "delicate glowing vibraphone chime", "cherished family heirloom"),
            ("Porch Lamp Ballad", "BRUSH_BALLAD", 74, "F Major", "heartwarming resolved major 9", "coming home after years away"),
        ]),
        ("CUE-07", "AWKWARD", "Awkward Moment", [
            ("Long Blink Duo", "DUO", 94, "G Major", "dry comic pauses with bass plucks", "funny sudden quiet pause"),
            ("Nervous Stir Bossa", "BOSSA", 108, "Bb Major", "shy hesitant rim-click bossa", "stirring coffee way too long"),
            ("Loose Shoelace Waltz", "WALTZ", 114, "F Major", "quirky halting 3/4 hiccups", "cute clumsy sidewalk fumble"),
            ("Dropped Spoon Vibe", "DORIAN_VIBE", 102, "C Major", "witty dry vibraphone + hi-hat", "tiny loud clatter in a quiet cafe"),
            ("Humming Pause Solo", "SOLO_PIANO", 86, "Bb Major", "sparse quirky off-beat piano chords", "awkwardly filling a silence"),
            ("Hallway Sidestep Shuffle", "STRIDE_SHUFFLE", 114, "G Major", "playful stop-and-go shuffle breaks", "both stepping the same way twice"),
            ("Wrong Seat Duo", "DUO", 96, "C Major", "dry understated jazz cadence", "realizing you sat at the wrong table"),
            ("Raised Eyebrow Vibe", "DORIAN_VIBE", 96, "G Dorian", "puzzled short vibraphone ping", "hearing a wildly odd comment"),
            ("Polite Chuckle Bossa", "BOSSA", 102, "F Major", "stiffly charming bossa comping", "smiling through mild confusion"),
            ("Forgot the Name Solo", "SOLO_PIANO", 82, "Eb Major", "unfinished quizzical piano phrase", "blanking on an old acquaintance"),
            ("Stuck Zipper Waltz", "WALTZ", 116, "Bb Major", "lighthearted comic 3/4 struggle", "cute everyday wardrobe snag"),
            ("Smooth Save Swing", "UPBEAT_SWING", 118, "G Major", "smiling quick jazz turnaround", "recovering with charming grace"),
        ]),
        ("CUE-08", "ADVENTURE", "Adventure", [
            ("Coastal Train Bossa", "BOSSA", 132, "F Major", "exhilarating sunlit coastal bossa", "gliding along sparkling cliffs"),
            ("Open Road Swing", "UPBEAT_SWING", 146, "Bb Major", "propulsive sparkling ride swing", "exciting sunny weekend departure"),
            ("Balloon Ride Waltz", "WALTZ", 138, "G Major", "soaring breezy 3/4 jazz waltz", "floating over patchwork hills"),
            ("Secret Cove Vibe", "DORIAN_VIBE", 126, "C Major", "sparkling curious vibraphone swing", "exploring sunny hidden rocks"),
            ("Creek Crossing Shuffle", "STRIDE_SHUFFLE", 138, "F Major", "buoyant spirited blues-shuffle", "hopping across stepping stones"),
            ("Sunrise Trail Duo", "DUO", 122, "C Major", "eager forward-striding upright bass", "fresh crisp morning hike"),
            ("Ferry Deck Bossa", "BOSSA", 128, "Bb Major", "bright sparkling maritime bossa", "sea breeze across the bow"),
            ("Windmill Sprint Swing", "UPBEAT_SWING", 148, "G Major", "nimble joyful stick-on-ride swing", "cycling past sunny meadows"),
            ("Ridge Lookout Waltz", "WALTZ", 134, "F Major", "whimsical triumphant 3/4 climb", "breathtaking valley panorama"),
            ("Starlight Camp Vibe", "DORIAN_VIBE", 122, "Eb Major", "bright adventurous vibraphone", "setting up lanterns under stars"),
            ("Weekend Quest Shuffle", "STRIDE_SHUFFLE", 136, "Bb Major", "optimistic jaunty stride bounce", "carefree spontaneous road trip"),
            ("Victory Vista Swing", "UPBEAT_SWING", 136, "C Major", "triumphant radiant West Coast trio", "celebrating the journey's peak"),
        ]),
        ("CUE-09", "REFLECTION", "Quiet Reflection", [
            ("Window Frost Solo", "SOLO_PIANO", 58, "Bb Major", "pure crystalline sparse major 7", "peaceful winter morning hush"),
            ("Evening Tea Duo", "DUO", 62, "C Major", "hushed warm piano + gentle bass", "calm solitary evening wind-down"),
            ("Still Lake Vibe", "DORIAN_VIBE", 66, "F Major", "soft floating translucent vibraphone", "mirror-calm twilight water"),
            ("Slow Rain 6/8", "SLOW_6_8", 60, "Eb Major", "unhurried swaying 6/8 hush", "deep peaceful breathing room"),
            ("Drifting Cloud Waltz", "WALTZ", 74, "G Major", "ultra-delicate slow 3/4 lullaby", "gentle wandering afternoon calm"),
            ("Hushed Hearth Ballad", "BRUSH_BALLAD", 64, "C Major", "silky hushed brushed-snare ballad", "quiet fireside gratitude"),
            ("Morning Mist Solo", "SOLO_PIANO", 60, "F Major", "fragile wide-spaced acoustic chords", "serene foggy meadow stillness"),
            ("Quiet Study Duo", "DUO", 66, "Bb Major", "calm warm middle-register voicings", "peaceful late-night focus"),
            ("Twilight Chime Vibe", "DORIAN_VIBE", 68, "C Major", "dreamy glowing vibraphone stillness", "soft hopeful contemplation"),
            ("Warm Lamp 6/8", "SLOW_6_8", 62, "G Major", "tender comforting 6/8 hush", "setting down the day's cares"),
            ("Steady Heart Ballad", "BRUSH_BALLAD", 66, "F Major", "warm steady reassuring ballad", "quiet inner confidence"),
            ("Open Window Solo", "SOLO_PIANO", 62, "C Major", "pure lingering major 6/9 decay", "clear peaceful fresh start"),
        ]),
        ("CUE-10", "CLOSING", "Closing & Resolution", [
            ("Midnight Waltz", "WALTZ", 92, "F Major", "tender sweeping 3/4 closing waltz", "warm glowing series goodnight"),
            ("Twilight Credits Bossa", "BOSSA", 112, "G Major", "smiling relaxed sunset bossa", "feel-good breezy finale credits"),
            ("Homeward 6/8", "SLOW_6_8", 74, "Bb Major", "soulful glowing 6/8 resolution", "heartfelt satisfying closure"),
            ("Moonlight Lullaby Solo", "SOLO_PIANO", 64, "G Major", "sweet simple tender solo melody", "peaceful smiling bedtime"),
            ("Firefly Finale Vibe", "DORIAN_VIBE", 84, "F Major", "magical shimmering vibraphone outro", "warm lingering twilight glow"),
            ("Last Cup Duo", "DUO", 80, "C Major", "intimate warm piano-bass farewell", "quiet affectionate parting"),
            ("Joyful Encore Swing", "UPBEAT_SWING", 126, "F Major", "cheerful classic upbeat outro", "happy radiant season wrap"),
            ("Starlit Walk Bossa", "BOSSA", 104, "Eb Major", "gentle velvet evening bossa", "contented stroll homeward"),
            ("Warm Blanket Outro Ballad", "BRUSH_BALLAD", 70, "Bb Major", "silky warm brushed closing ballad", "cozy complete peace"),
            ("New Morning Waltz", "WALTZ", 98, "F Major", "hopeful bright 3/4 turnaround", "smiling promise of tomorrow"),
            ("Grateful Heart 6/8", "SLOW_6_8", 76, "C Major", "affectionate glowing 6/8 goodbye", "warm bittersweet gratitude"),
            ("Grand Curtain Stride", "STRIDE_SHUFFLE", 130, "F Major", "jaunty celebratory trio bow", "unforgettable upbeat finale"),
        ]),
    ]

    for cat_code, slug, cat_label, items in cat_b4_defs:
        folder = cat_code.lower()
        for idx, (sub_name, st, bpm, key, harm, mood) in enumerate(items, start=1):
            fid = f"B4_{cat_code.replace('-', '_')}_{slug}_{idx:02d}_FULL"
            uid = f"B4_{cat_code.replace('-', '_')}_{slug}_{idx:02d}_UND"
            st_name, meter, inst, arr = STYLE_PROFILES[st]
            pr_f = make_b4_prompt(fid, st_name, meter, bpm, key, inst, harm, arr, mood)
            sanitize_check(fid, pr_f)
            tracks.append({
                "id": fid, "name": f"[B4] {cat_code} {sub_name} (Full)", "category": cat_code, "cueType": "Full Cue",
                "bpm": bpm, "key": key, "feel": f"{st_name.title()} — {sub_name}", "instruments": inst,
                "pairId": uid, "mp3Path": f"{folder}/{fid}.mp3", "prompt": pr_f
            })

            pr_u = make_b4_prompt(
                uid, f"minimalist low-density {st_name}", meter, bpm, key, inst, harm,
                f"stripped-down sparse accompaniment version of {arr}, middle-register chords, wide open breathing space, restrained dynamics",
                f"subtle low-density {mood}"
            )
            sanitize_check(uid, pr_u)
            tracks.append({
                "id": uid, "name": f"[B4] {cat_code} {sub_name} (Underscore)", "category": cat_code, "cueType": "Underscore",
                "bpm": bpm, "key": key, "feel": f"Underscore {st_name.title()}", "instruments": inst,
                "pairId": fid, "mp3Path": f"{folder}/{uid}.mp3", "prompt": pr_u
            })

        bonus_styles = {
            "CUE-01": ("WALTZ", 122, "F Major"),
            "CUE-02": ("UPBEAT_SWING", 142, "C Major"),
            "CUE-03": ("SOLO_PIANO", 60, "C Minor"),
            "CUE-04": ("BRUSH_BALLAD", 74, "Bb Major"),
            "CUE-05": ("DORIAN_VIBE", 110, "D Dorian"),
            "CUE-06": ("WALTZ", 108, "G Major"),
            "CUE-07": ("BOSSA", 104, "F Major"),
            "CUE-08": ("STRIDE_SHUFFLE", 138, "G Major"),
            "CUE-09": ("BRUSH_BALLAD", 64, "Eb Major"),
            "CUE-10": ("SLOW_6_8", 74, "F Major"),
        }
        st_b, bpm_b, key_b = bonus_styles[cat_code]
        bid = f"B4_{cat_code.replace('-', '_')}_{slug}_BONUS"
        st_name, meter, inst, arr = STYLE_PROFILES[st_b]
        pr_b = make_b4_prompt(bid, st_name, meter, bpm_b, key_b, inst, f"signature finale {key_b} jazz harmony", arr, f"grand-finale {cat_label.lower()} spotlight")
        sanitize_check(bid, pr_b)
        tracks.append({
            "id": bid, "name": f"[B4] {cat_code} {cat_label} — Finale {st_name.title()}", "category": cat_code, "cueType": "Full Cue",
            "bpm": bpm_b, "key": key_b, "feel": st_name.title(), "instruments": inst,
            "pairId": "", "mp3Path": f"{folder}/{bid}.mp3", "prompt": pr_b
        })

    # 3. Character Motifs B4 (24 tracks: 6 archetypes x 4 finale variants)
    char_b4 = [
        ("CURIOUS", "Curious Explorer", [("UPBEAT_SWING", 138, "C Major"), ("BOSSA", 124, "F Major"), ("DORIAN_VIBE", 112, "E Dorian"), ("WALTZ", 130, "G Major")]),
        ("SHY", "Shy Dreamer", [("SOLO_PIANO", 64, "F Major"), ("BRUSH_BALLAD", 68, "Bb Major"), ("DUO", 78, "Eb Major"), ("WALTZ", 96, "C Major")]),
        ("PLAYFUL", "Quirky Trickster", [("STRIDE_SHUFFLE", 146, "Bb Major"), ("BOSSA", 132, "G Major"), ("UPBEAT_SWING", 142, "F Major"), ("DORIAN_VIBE", 118, "G Dorian")]),
        ("HELPER", "Warm Confidant", [("BRUSH_BALLAD", 72, "Eb Major"), ("SLOW_6_8", 76, "F Major"), ("WALTZ", 114, "G Major"), ("DUO", 86, "Bb Major")]),
        ("THINKER", "Earnest Thinker", [("SOLO_PIANO", 62, "C Minor"), ("SLOW_6_8", 68, "D Minor"), ("BRUSH_BALLAD", 66, "G Minor"), ("DORIAN_VIBE", 96, "A Dorian")]),
        ("ENSEMBLE", "Circle of Friends", [("UPBEAT_SWING", 140, "F Major"), ("WALTZ", 128, "G Major"), ("BOSSA", 122, "C Major"), ("STRIDE_SHUFFLE", 136, "Bb Major")]),
    ]
    for acode, alabel, variants in char_b4:
        for vidx, (st, bpm, key) in enumerate(variants, start=1):
            tid = f"B4_CHAR_{acode}_V{vidx}"
            st_name, meter, inst, arr = STYLE_PROFILES[st]
            pr = make_b4_prompt(tid, st_name, meter, bpm, key, inst, f"character-driven {key} jazz harmony", arr, f"{alabel.lower()} grand-finale motif in {st_name}")
            sanitize_check(tid, pr)
            tracks.append({
                "id": tid, "name": f"[B4] CHAR {alabel} — {st_name.title()}", "category": "CHAR", "cueType": "Full Cue",
                "bpm": bpm, "key": key, "feel": st_name.title(), "instruments": inst,
                "pairId": "", "mp3Path": f"char/{tid}.mp3", "prompt": pr
            })

    # 4. Transitions & Stingers B4 (20 tracks)
    trns_b4 = [
        ("GOLDEN_WALTZ", "Golden 3/4 Waltz Tag", "WALTZ", 128, "F Major"),
        ("HARBOR_BOSSA", "Harbor Bossa Bridge", "BOSSA", 124, "C Major"),
        ("DETECTIVE_VIBE", "Detective Vibe Spark", "DORIAN_VIBE", 110, "E Dorian"),
        ("CAPER_STRIDE", "Caper Stride Wink", "STRIDE_SHUFFLE", 148, "Bb Major"),
        ("TWILIGHT_SOLO", "Twilight Solo Cadence", "SOLO_PIANO", 64, "D Minor"),
        ("SOUL_6_8", "Soulful 6/8 Nod", "SLOW_6_8", 74, "F Major"),
        ("WOOD_BASS", "Woody Bass Punchline", "DUO", 118, "G Major"),
        ("FINALE_SWING", "Finale Ride Swing Tag", "UPBEAT_SWING", 144, "F Major"),
        ("SATIN_BRUSH", "Satin Brush Resolve", "BRUSH_BALLAD", 70, "Bb Major"),
        ("TERRACE_BOSSA", "Terrace Rimshot Tag", "BOSSA", 120, "G Major"),
        ("SNOW_WALTZ", "Snowflake 3/4 Tag", "WALTZ", 122, "Eb Major"),
        ("KEYHOLE_VIBE", "Keyhole Vibe Chime", "DORIAN_VIBE", 104, "G Dorian"),
        ("SKIP_SHUFFLE", "Skipping Shuffle Hop", "STRIDE_SHUFFLE", 140, "C Major"),
        ("SUNRISE_SOLO", "Sunrise Solo Chord", "SOLO_PIANO", 62, "F Major"),
        ("EVENING_6_8", "Evening 6/8 Sway", "SLOW_6_8", 72, "C Major"),
        ("SMILE_DUO", "Warm Duo Cadence", "DUO", 108, "Bb Major"),
        ("BRIGHT_BUMPER", "Bright Swing Bumper", "UPBEAT_SWING", 136, "G Major"),
        ("VELVET_OUTRO", "Velvet Ballad Tag", "BRUSH_BALLAD", 68, "F Major"),
        ("STAR_WALTZ", "Starlight Waltz Turn", "WALTZ", 114, "Bb Major"),
        ("GRAND_BOW", "Grand Finale Trio Bow", "STRIDE_SHUFFLE", 142, "F Major"),
    ]
    for tcode, tlabel, st, bpm, key in trns_b4:
        tid = f"B4_TRNS_{tcode}"
        st_name, meter, inst, arr = STYLE_PROFILES[st]
        pr = make_b4_prompt(tid, f"concise {st_name} transition", meter, bpm, key, inst, f"crisp {key} jazz turnaround", f"punchy transitional cadence featuring {arr}", tlabel.lower())
        sanitize_check(tid, pr)
        tracks.append({
            "id": tid, "name": f"[B4] TRNS {tlabel}", "category": "TRNS", "cueType": "Stinger",
            "bpm": bpm, "key": key, "feel": st_name.title(), "instruments": inst,
            "pairId": "", "mp3Path": f"trns/{tid}.mp3", "prompt": pr
        })

    assert len(tracks) == 300, f"Expected 300 Batch 4 tracks, got {len(tracks)}"
    for i, t in enumerate(tracks):
        t["audioRepo"] = "warm-jazz-bgm-audio-6" if i < 150 else "warm-jazz-bgm-audio-7"

    MANIFEST_PATH.write_text(json.dumps(tracks, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Batch 4 Manifest generated: {len(tracks)} total. Repo split: 150 -> audio-6, 150 -> audio-7. All sanitized!")


if __name__ == "__main__":
    build_batch4()
