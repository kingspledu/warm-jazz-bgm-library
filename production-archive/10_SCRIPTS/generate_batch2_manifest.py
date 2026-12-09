import json
from pathlib import Path

ROOT = Path(r"<PROJECT_ROOT>")
MANIFEST_PATH = ROOT / "10_SCRIPTS" / "batch2_manifest.json"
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


def make_b2_prompt(title: str, style_tag: str, meter: str, bpm: int, key: str, instruments: str, harmony: str, arrangement: str, mood: str) -> str:
    p = (
        f'Create a 100% pure acoustic instrumental {style_tag} titled "{title}". '
        f"Time signature & Tempo: {meter}, {bpm} BPM, {key}. "
        f"Instrumentation: {instruments}. "
        f"Harmony & Mood: {harmony}; {mood}. "
        f"Arrangement: {arrangement}. "
        f"Structure: clean immediate musical intro starting right at bar 1 with continuous flow. Never begin with an ending cadence, fade-out, or silence gap. Pure acoustic instrumental music only."
    )
    return " ".join(p.split())


# Distinct high-contrast musical styles cycled across categories for vivid variety!
STYLE_PROFILES = {
    "WALTZ": ("jazz waltz", "genuine 3/4 jazz waltz", "Acoustic Piano; Upright Bass; Swirling Brushes", "cascading waltz arpeggios, upright bass on beat 1, graceful swaying brushes"),
    "BOSSA": ("West Coast bossa nova jazz trio", "4/4 crisp Brazilian bossa nova", "Acoustic Piano; Upright Bass; Cross-Stick Rimshot & Brushes", "syncopated bossa piano comping, bouncy two-feel upright bass, gentle rim-click cross-stick"),
    "SOLO_PIANO": ("solo acoustic jazz piano piece", "rubato-feel 4/4 or 3/4", "Solo Acoustic Piano Only (no drums, no bass)", "pure intimate solo piano with expressive left-hand movement and wide breathing space"),
    "DUO": ("acoustic piano and upright bass duo", "relaxed 4/4", "Acoustic Piano; Upright Bass (no drums)", "intimate conversational interplay between warm piano voicings and woody upright bass"),
    "DORIAN_VIBE": ("cool jazz vibraphone quartet", "4/4 cool mystery groove", "Vibraphone; Upright Bass; Acoustic Piano; Dry Brushed Hi-Hat", "shimmering vibraphone lead motif, sneaky upright bass ostinato, crisp dry hi-hat"),
    "STRIDE_SHUFFLE": ("upbeat stride and blues-shuffle jazz trio", "4/4 energetic blues-shuffle swing", "Acoustic Piano; Upright Bass; Stick-on-Ride Jazz Drums", "jaunty stride left hand, witty staccato riffs, playful stop-time breaks with bass replies"),
    "SLOW_6_8": ("slow 6/8 acoustic jazz blues ballad", "6/8 swaying slow blues", "Acoustic Piano; Upright Bass; Soft Brushed Snare", "deep 6/8 gospel-jazz sway, soulful blue notes, tender lingering chords"),
    "UPBEAT_SWING": ("crisp upbeat West Coast swing trio", "4/4 lively medium-up swing", "Acoustic Piano; Upright Bass; Crisp Ride Cymbal & Light Sticks", "bright nimble piano lines, propulsive walking upright bass, sparkling ride cymbal"),
    "SPARSE_UND": ("minimalist low-density jazz trio underscore", "4/4 gentle pulse", "Acoustic Piano; Upright Bass; Whisper Brushes", "ultra-sparse middle-register piano chords, calm minimal bass, wide open acoustic space"),
}


def build_batch2():
    tracks = []

    # 1. Start with our 5 ALREADY VERIFIED High-Contrast B2 Pilots!
    pilots_done = [
        ("B2_PILOT_01_WALTZ", "[B2] Winter Jazz Waltz 3/4", "CUE-06", "Full Cue", 136, "F Major", "3/4 Jazz Waltz", "Acoustic Piano; Upright Bass; Brushed Drums", "", "b2-pilot/B2_PILOT_01_WALTZ.mp3"),
        ("B2_PILOT_02_BOSSA", "[B2] Sunlit West Coast Bossa Nova", "CUE-01", "Full Cue", 124, "C Major", "Crisp Brazilian Bossa Nova", "Acoustic Piano; Upright Bass; Cross-Stick Rimshot & Brushes", "", "b2-pilot/B2_PILOT_02_BOSSA.mp3"),
        ("B2_PILOT_03_SOLO_MINOR", "[B2] Rainy Window Solo Minor Piano", "CUE-03", "Full Cue", 64, "D Minor", "Rubato Solo Piano Ballad", "Solo Acoustic Piano Only", "", "b2-pilot/B2_PILOT_03_SOLO_MINOR.mp3"),
        ("B2_PILOT_04_DORIAN_MYSTERY", "[B2] Dorian Detective Vibraphone Mystery", "CUE-05", "Full Cue", 108, "G Dorian", "Cool Spy-Mystery Dorian Ostinato", "Vibraphone; Upright Bass; Acoustic Piano; Dry Brushed Hi-Hat", "", "b2-pilot/B2_PILOT_04_DORIAN_MYSTERY.mp3"),
        ("B2_PILOT_05_STRIDE_COMEDY", "[B2] Upbeat Stride & Blues-Shuffle Comedy", "CUE-02", "Full Cue", 144, "Bb Major", "Stride & Blues-Shuffle Swing", "Acoustic Piano; Upright Bass; Stick-on-Ride Jazz Drums", "", "b2-pilot/B2_PILOT_05_STRIDE_COMEDY.mp3"),
    ]
    for tid, name, cat, ctype, bpm, key, feel, inst, pair, mp3 in pilots_done:
        tracks.append({
            "id": tid, "name": name, "category": cat, "cueType": ctype, "bpm": bpm, "key": key,
            "feel": feel, "instruments": inst, "pairId": pair, "mp3Path": mp3, "alreadyDone": True, "prompt": ""
        })

    # 2. MAIN Theme High-Contrast Variations (6 tracks)
    main_b2 = [
        ("B2_MAIN_WALTZ", "Quickstep Porch — 3/4 Waltz Variation", "Full Cue", "WALTZ", 132, "F Major", "bright sparkling major 6/9 and major 7", "joyful swirling wintry waltz echo of the main theme"),
        ("B2_MAIN_BOSSA", "Quickstep Porch — Coastal Bossa Variation", "Full Cue", "BOSSA", 122, "F Major", "breezy major 7 and dominant 9 bossa chords", "sunlit relaxed afternoon cafe bounce"),
        ("B2_MAIN_SOLO_NIGHT", "Quickstep Porch — Midnight Solo Piano", "Full Cue", "SOLO_PIANO", 70, "F Major / D Minor", "tender bittersweet major 7 and minor 9 voicings", "quiet late-night solitary piano reflection"),
        ("B2_MAIN_VIBE_DREAM", "Quickstep Porch — Vibraphone Daydream", "Full Cue", "DORIAN_VIBE", 104, "Bb Major", "lush major 9 and lydian shimmer", "magical sunlit daydream with shimmering vibraphone"),
        ("B2_MAIN_BLUES_6_8", "Quickstep Porch — 6/8 Warm Blues Reprise", "Full Cue", "SLOW_6_8", 74, "F Major", "soulful gospel-jazz dominant 9 and blues inflections", "heartfelt emotional warmth and depth"),
        ("B2_MAIN_UPBEAT_OPENER", "Quickstep Porch — Upbeat Stick-Ride Opener", "Full Cue", "UPBEAT_SWING", 138, "F Major", "crisp bright major 6/9 and ii-V-I turnarounds", "exuberant energetic season opener"),
    ]
    for tid, name, ctype, st, bpm, key, harm, mood in main_b2:
        st_name, meter, inst, arr = STYLE_PROFILES[st]
        pr = make_b2_prompt(tid, st_name, meter, bpm, key, inst, harm, arr, mood)
        sanitize_check(tid, pr)
        tracks.append({
            "id": tid, "name": name, "category": "MAIN", "cueType": ctype, "bpm": bpm, "key": key,
            "feel": st_name.title(), "instruments": inst, "pairId": "", "mp3Path": f"main/{tid}.mp3", "alreadyDone": False, "prompt": pr
        })

    # 3. 10 Core Scene Categories × 24–25 high-contrast tracks = 245 new tracks (+ 5 pilots = 250!)
    # Each category gets 12 distinct situations (Full + Underscore = 24, or 12 Full + 12 Underscore with diverse styles!)
    cat_b2_defs = [
        ("CUE-01", "DAILY", "Daily Life", [
            ("Bakery Morning Bossa", "BOSSA", 122, "C Major", "sunny major 7 and 6/9 bossa chords", "fresh pastries and warm sunlit street"),
            ("Park Carousel Waltz", "WALTZ", 130, "F Major", "lilting major 6 and secondary dominants", "graceful breezy park afternoon"),
            ("Quiet Bookstore Duo", "DUO", 96, "Bb Major", "cozy major 7 and minor 7 voicings", "unhurried browsing among wooden shelves"),
            ("Bus Window Daydream", "DORIAN_VIBE", 106, "Eb Major", "airy major 9 with gentle vibraphone chime", "watching town streets glide past"),
            ("Farmer Market Swing", "UPBEAT_SWING", 128, "G Major", "bright playful ii-V-I swing", "bustling friendly morning errands"),
            ("Rainy Porch Solo", "SOLO_PIANO", 82, "F Major", "warm tender major 7 and subtle passing chords", "peaceful indoor afternoon rain"),
            ("Laundry Day Shuffle", "STRIDE_SHUFFLE", 120, "C Major", "cheerful blues-tinted major 6", "breezy domestic rhythm and good humor"),
            ("Late Brunch Bossa", "BOSSA", 116, "Bb Major", "smooth satin bossa major 9", "easygoing weekend table warmth"),
            ("Dog Walk 3/4", "WALTZ", 126, "G Major", "buoyant bright 3/4 jazz harmony", "cheerful trotting neighborhood stroll"),
            ("Afternoon Tea Duo", "DUO", 92, "Eb Major", "warm round major 6/9 voicings", "gentle relaxed companionship"),
            ("Corner Newsstand", "UPBEAT_SWING", 124, "F Major", "crisp classic West Coast swing", "lively neighborhood greeting"),
            ("Sunset Commute 6/8", "SLOW_6_8", 80, "Bb Major", "warm golden 6/8 gospel-jazz comfort", "unwinding after an ordinary day"),
        ]),
        ("CUE-02", "COMEDY", "Comedy & Mischief", [
            ("Stride Piano Chase", "STRIDE_SHUFFLE", 148, "Bb Major", "jaunty blues-scale stride riffs", "energetic playful backyard pursuit"),
            ("Sneaky Vibe Tiptoe", "DORIAN_VIBE", 118, "G Minor / Dorian", "quirky chromatic staccato", "mischievous secret prank setup"),
            ("Wobbly Bicycle Waltz", "WALTZ", 142, "C Major", "playful off-kilter 3/4 comedy", "clumsy spinning comic tumble"),
            ("Cheeky Bossa Excuse", "BOSSA", 130, "F Major", "witty syncopated bossa dominant 9", "smoothly talking out of trouble"),
            ("Bass-Piano Banter Duo", "DUO", 136, "G Major", "punchy call-and-response blues licks", "witty verbal sparring feel"),
            ("Popcorn Staccato Solo", "SOLO_PIANO", 140, "C Major", "ragtime-tinged playful stride jumps", "bubbly solo comedic mischief"),
            ("Kitchen Chaos Shuffle", "STRIDE_SHUFFLE", 144, "F Major", "stop-time breaks with bass plucks", "hilarious baking mishap"),
            ("Sly Wink Swing", "UPBEAT_SWING", 134, "Eb Major", "clever syncopated jazz punches", "innocent cheeky triumph"),
            ("Upside-Down Hat Waltz", "WALTZ", 138, "Bb Major", "whimsical merry-go-round jazz", "silly goofy moment"),
            ("Tip-Toe Vibraphone Duo", "DORIAN_VIBE", 122, "D Dorian", "playful dry rimshots and vibe stabs", "hiding behind the sofa"),
            ("Bouncing Ball Blues", "STRIDE_SHUFFLE", 146, "G Major", "energetic 12-bar blues shuffle", "unstoppable playful energy"),
            ("Misplaced Glasses", "DUO", 128, "F Major", "lighthearted pizzicato bass wit", "cute everyday absentmindedness"),
        ]),
        ("CUE-03", "MELANCHOLY", "Melancholy", [
            ("Empty Train Solo", "SOLO_PIANO", 62, "C Minor", "stark minor 9 and descending chromatic bass", "quiet profound solitude"),
            ("Rain on Glass 6/8", "SLOW_6_8", 66, "D Minor", "aching 6/8 minor blues ballad", "heavy grey afternoon longing"),
            ("Forgotten Bench Waltz", "WALTZ", 84, "G Minor", "bittersweet weeping 3/4 minor waltz", "wistful turning back of memory"),
            ("Cold Hallway Duo", "DUO", 68, "A Minor", "hollow sparse minor 11 voicings", "quiet lonely evening at home"),
            ("Distant Streetlamp Vibe", "DORIAN_VIBE", 72, "E Minor", "fragile shimmering minor vibraphone", "chilly twilight ache"),
            ("Quiet Goodbye Solo", "SOLO_PIANO", 58, "F Minor", "deep rubato minor 9 with long silences", "tender heartbreaking quiet"),
            ("Faded Ribbon 6/8", "SLOW_6_8", 70, "G Minor", "sorrowful 6/8 minor-to-major sigh", "small ray of fragile hope"),
            ("Walking Home Alone", "DUO", 74, "D Minor", "slow heavy upright bass footsteps", "quiet dignity in disappointment"),
            ("Autumn Fog Waltz", "WALTZ", 78, "C Minor", "misty melancholic 3/4 piano trio", "gentle overcast wistfulness"),
            ("Silent Kitchen Solo", "SOLO_PIANO", 64, "E Minor", "minimal sparse single-note melody", "empty house stillness"),
            ("Last Bus Gone", "SLOW_6_8", 68, "A Minor", "bluesy nocturnal 6/8 lament", "tired quiet resignation"),
            ("Small Tear Hope", "DUO", 72, "D Minor / F Major", "minor 7 gently resolving to major 6", "comfort slowly returning"),
        ]),
        ("CUE-04", "FRIENDSHIP", "Friendship & Warmth", [
            ("Two Cups of Cocoa 6/8", "SLOW_6_8", 78, "Bb Major", "soulful warm gospel-jazz major 9", "deep comforting closeness"),
            ("Sunny Picnic Bossa", "BOSSA", 114, "F Major", "breezy affectionate bossa major 7", "laughing together on the grass"),
            ("Spinning Together Waltz", "WALTZ", 118, "Eb Major", "sweeping warm 3/4 jazz waltz", "joyful shared celebration"),
            ("Heart-to-Heart Duo", "DUO", 86, "C Major", "intimate warm piano-bass interplay", "sincere trusting friendship"),
            ("Backyard Hammock Vibe", "DORIAN_VIBE", 94, "G Major", "gentle glowing vibraphone + piano", "peaceful summer companionship"),
            ("Reunion Hug Solo", "SOLO_PIANO", 76, "Bb Major", "rich heartfelt major 6/9 chords", "tender emotional reunion"),
            ("Cheer Up Swing", "UPBEAT_SWING", 116, "F Major", "encouraging bright warm swing", "lifting a friend's spirits"),
            ("Evening Walk Bossa", "BOSSA", 104, "Eb Major", "soft velvet dusk bossa nova", "easy quiet understanding"),
            ("Shared Secret Waltz", "WALTZ", 108, "C Major", "cozy swirling 3/4 warmth", "fond loyal camaraderie"),
            ("Thank You Note 6/8", "SLOW_6_8", 74, "F Major", "sincere glowing 6/8 ballad", "quiet deep gratitude"),
            ("Old Joke Laugh Shuffle", "STRIDE_SHUFFLE", 122, "Bb Major", "warm playful blues-shuffle grin", "shared silly laughter"),
            ("Always Here Duo", "DUO", 82, "G Major", "steady reassuring walking harmony", "unwavering loyal warmth"),
        ]),
        ("CUE-05", "CURIOSITY", "Curiosity & Mystery", [
            ("Magnifying Glass Vibe", "DORIAN_VIBE", 112, "D Dorian", "sly repeating detective ostinato", "playful neighborhood sleuthing"),
            ("Creaky Attic Waltz", "WALTZ", 116, "A Minor / Dorian", "mysterious tiptoeing 3/4 jazz", "discovering an old dusty box"),
            ("Coded Letter Duo", "DUO", 104, "G Dorian", "staccato upright bass + crisp piano", "solving a clever riddle"),
            ("Midnight Catwalk Bossa", "BOSSA", 114, "C Minor / Dorian", "cool nocturnal spy bossa nova", "sleek playful curiosity"),
            ("Hidden Passage Vibe", "DORIAN_VIBE", 102, "E Dorian", "shimmering mysterious vibraphone", "peeking behind a secret door"),
            ("Clockwork Clue Solo", "SOLO_PIANO", 110, "D Minor", "repeating intricate piano ostinato", "focused puzzle solving"),
            ("Footstep Trail Shuffle", "STRIDE_SHUFFLE", 118, "G Minor", "sneaky blues-shuffle detective groove", "following mysterious tracks"),
            ("Strange Keyhole Duo", "DUO", 98, "A Dorian", "sparse intriguing chromatic chords", "curious anticipation without fear"),
            ("Starlight Telescope", "WALTZ", 108, "E Dorian / G Major", "wondrous curious 3/4 shimmer", "peering at the night sky"),
            ("Locked Diary Vibe", "DORIAN_VIBE", 106, "C Dorian", "cool dry hi-hat + quirky vibe motif", "tiny thrilling secret"),
            ("Whimsical Riddle Swing", "UPBEAT_SWING", 120, "D Minor / F Major", "nimble inquisitive swing lines", "piecing clues together"),
            ("Aha Discovery Bossa", "BOSSA", 118, "F Major", "bright resolving bossa lift", "delighted sudden realization"),
        ]),
        ("CUE-06", "NOSTALGIA", "Nostalgia", [
            ("Snowglobe Waltz 3/4", "WALTZ", 114, "Eb Major", "wondrous nostalgic cascading 3/4", "childhood winter memory"),
            ("Old Porch 6/8 Blues", "SLOW_6_8", 72, "Bb Major", "warm soulful bittersweet 6/8", "remembering summer evenings"),
            ("Yellowed Photo Solo", "SOLO_PIANO", 68, "F Major / D Minor", "tender rubato major/minor sway", "flipping through an old album"),
            ("Seaside Pier Bossa", "BOSSA", 102, "C Major", "dreamy vintage coastal bossa", "distant sunlit vacation memory"),
            ("Firefly Jar Vibe", "DORIAN_VIBE", 86, "Bb Major", "sparkling nostalgic vibraphone glow", "magical childhood twilight"),
            ("Grandma Kitchen Duo", "DUO", 80, "F Major", "cozy woody bass and warm piano", "comforting scent of the past"),
            ("Carousel Dusk Waltz", "WALTZ", 104, "G Major", "bittersweet turning 3/4 nostalgia", "golden hour fading gently"),
            ("First Bicycle Solo", "SOLO_PIANO", 84, "C Major", "innocent lyrical acoustic melody", "fond proud childhood memory"),
            ("Rainy Attic 6/8", "SLOW_6_8", 74, "Eb Major", "hushed warm 6/8 reminiscence", "finding forgotten childhood toys"),
            ("Autumn Train Vibe", "DORIAN_VIBE", 92, "F Major", "gentle swaying vibraphone + brushes", "passing golden autumn trees"),
            ("Paper Lanterns Duo", "DUO", 76, "Bb Major", "delicate lingering major 9", "peaceful glowing memory"),
            ("Home Again Waltz", "WALTZ", 108, "F Major", "heartwarming resolved 3/4", "returning to a beloved place"),
        ]),
        ("CUE-07", "AWKWARD", "Awkward Moment", [
            ("Cricket Pause Duo", "DUO", 94, "C Major", "long comic rests with tiny bass plucks", "painfully funny silence"),
            ("Nervous Tapping Bossa", "BOSSA", 108, "F Major", "shy hesitant rim-click bossa", "fidgeting with a coffee cup"),
            ("Crooked Bowtie Waltz", "WALTZ", 112, "Bb Major", "quirky halting 3/4 hiccups", "mildly flustered polite smile"),
            ("Oops Dropped It Vibe", "DORIAN_VIBE", 102, "G Major", "dry witty vibraphone + rimshot", "cute clumsy slip-up"),
            ("Clearing Throat Solo", "SOLO_PIANO", 88, "F Major", "sparse hesitant off-beat piano chords", "trying to change the topic"),
            ("Side-Eye Shuffle", "STRIDE_SHUFFLE", 114, "C Major", "playful stop-and-go shuffle breaks", "caught in a tiny white lie"),
            ("Wrong Door Duo", "DUO", 98, "Eb Major", "dry understated jazz cadence", "backing out sheepishly"),
            ("Wait What Vibe", "DORIAN_VIBE", 96, "D Dorian", "puzzled short vibraphone question", "unexpected bizarre remark"),
            ("Polite Nod Bossa", "BOSSA", 100, "G Major", "stiffly charming bossa comping", "pretending to understand"),
            ("Trailing Off Solo", "SOLO_PIANO", 82, "Bb Major", "unfinished quirky piano phrase", "forgetting mid-sentence"),
            ("Stuck Umbrella Waltz", "WALTZ", 118, "F Major", "lighthearted comic struggle", "funny everyday inconvenience"),
            ("Breezy Recovery Swing", "UPBEAT_SWING", 116, "C Major", "smiling quick jazz turnaround", "laughing it off smoothly"),
        ]),
        ("CUE-08", "ADVENTURE", "Adventure", [
            ("Coastal Road Bossa", "BOSSA", 132, "G Major", "energetic breezy sunlit bossa", "setting out on a sunny day trip"),
            ("Upbeat Express Swing", "UPBEAT_SWING", 142, "F Major", "propulsive ride cymbal + bright piano", "exciting brisk train departure"),
            ("Hilltop Breeze Waltz", "WALTZ", 138, "C Major", "soaring exhilarating 3/4 jazz waltz", "running down a grassy hill"),
            ("Map & Compass Vibe", "DORIAN_VIBE", 124, "F Major", "sparkling curious vibraphone swing", "exploring an uncharted trail"),
            ("Skipping Stones Shuffle", "STRIDE_SHUFFLE", 136, "Bb Major", "buoyant spirited blues-shuffle", "playful outdoor riverbank fun"),
            ("Dawn Departure Duo", "DUO", 120, "G Major", "eager forward-walking upright bass", "fresh early-morning excitement"),
            ("Harbor Ferry Bossa", "BOSSA", 126, "Eb Major", "bright sparkling maritime bossa", "crossing sunny sparkling water"),
            ("Bicycle Sprint Swing", "UPBEAT_SWING", 146, "C Major", "nimble sparkling stick-on-ride swing", "racing the sunset breeze"),
            ("Forest Trail Waltz", "WALTZ", 130, "F Major", "whimsical joyful woodland 3/4", "discovering a hidden clearing"),
            ("Secret Island Vibe", "DORIAN_VIBE", 122, "G Major", "bright adventurous vibraphone motif", "thrilling harmless discovery"),
            ("Open Sky Shuffle", "STRIDE_SHUFFLE", 134, "F Major", "exuberant optimistic stride bounce", "carefree weekend freedom"),
            ("Summit Smile Swing", "UPBEAT_SWING", 132, "Bb Major", "triumphant sunny jazz trio", "reaching the top of the hill"),
        ]),
        ("CUE-09", "REFLECTION", "Quiet Reflection", [
            ("Dawn Window Solo", "SOLO_PIANO", 60, "F Major", "pure crystalline sparse major 7", "still peaceful early morning"),
            ("Midnight Ink Duo", "DUO", 64, "Bb Major", "hushed warm piano + rare bass sustain", "quiet late-night journaling"),
            ("Starlight Mist Vibe", "DORIAN_VIBE", 66, "Eb Major", "soft floating vibraphone + piano", "serene stargazing calm"),
            ("Gentle Tide 6/8", "SLOW_6_8", 62, "C Major", "unhurried swaying 6/8 hush", "deep peaceful breathing space"),
            ("Candlelight Waltz", "WALTZ", 76, "F Major", "ultra-delicate slow 3/4 lullaby", "cozy quiet evening thoughts"),
            ("Snowfall Silence Solo", "SOLO_PIANO", 58, "Bb Major", "fragile wide-spaced acoustic notes", "hushed winter stillness"),
            ("Raindrop Study Duo", "DUO", 66, "G Major", "calm warm middle-register voicings", "peaceful focused reflection"),
            ("Soft Horizon Vibe", "DORIAN_VIBE", 68, "F Major", "dreamy translucent vibraphone glow", "quiet hopeful contemplation"),
            ("Tea Steam Solo", "SOLO_PIANO", 62, "Eb Major", "warm intimate unhurried chords", "solitary afternoon peace"),
            ("Dusk Lantern 6/8", "SLOW_6_8", 64, "Bb Major", "tender comforting 6/8 hush", "letting go of small worries"),
            ("Quiet Courage Duo", "DUO", 70, "C Major", "gentle rising warm harmony", "calm inner resolve"),
            ("Peaceful Sigh Solo", "SOLO_PIANO", 60, "F Major", "pure lingering major 6/9 decay", "serene complete stillness"),
        ]),
        ("CUE-10", "CLOSING", "Closing & Resolution", [
            ("Goodnight Waltz 3/4", "WALTZ", 92, "F Major", "tender sweeping 3/4 closing waltz", "warm glowing twilight ending"),
            ("Golden Credits Bossa", "BOSSA", 112, "Bb Major", "smiling relaxed sunset bossa nova", "feel-good episode credits"),
            ("Warm Hearth 6/8", "SLOW_6_8", 74, "F Major", "soulful glowing 6/8 resolution", "heartfelt emotional wrap-up"),
            ("Lullaby Piano Solo", "SOLO_PIANO", 66, "C Major", "sweet simple tender solo melody", "peaceful bedtime closing"),
            ("Twilight Stars Vibe", "DORIAN_VIBE", 84, "Eb Major", "magical shimmering vibraphone outro", "lingering dreamy aftertaste"),
            ("Porch Light Duo", "DUO", 82, "F Major", "intimate warm piano-bass farewell", "quiet smiling goodnight"),
            ("Sunny Encore Swing", "UPBEAT_SWING", 122, "Bb Major", "cheerful classic upbeat outro", "happy energetic wrap-up"),
            ("Homeward Stroll Bossa", "BOSSA", 104, "C Major", "gentle breezy evening bossa", "contented walk home"),
            ("Sweet Tomorrow Waltz", "WALTZ", 98, "G Major", "hopeful bright 3/4 turnaround", "looking forward to tomorrow"),
            ("Final Chord Solo", "SOLO_PIANO", 70, "Bb Major", "warm lingering major 6/9 cadence", "sincere quiet closure"),
            ("Smiling Blues 6/8", "SLOW_6_8", 78, "F Major", "warm affectionate 6/8 goodbye", "bittersweet happy smile"),
            ("Curtain Call Shuffle", "STRIDE_SHUFFLE", 126, "F Major", "jaunty celebratory trio bow", "upbeat charming finale"),
        ]),
    ]

    for cat_code, slug, cat_label, items in cat_b2_defs:
        folder = cat_code.lower()
        # Keep total at 250 across 10 categories: 5 pilots already belong to CUE-01,02,03,05,06 (1 each)
        # So for those 5 categories we emit 12 Full + 12 Underscore = 24 new (+1 pilot = 25);
        # For the other 5 categories (CUE-04,07,08,09,10) we emit 12 Full + 12 Underscore + 1 Bonus Solo/Vibe = 25!
        for idx, (sub_name, st, bpm, key, harm, mood) in enumerate(items, start=1):
            fid = f"B2_{cat_code.replace('-', '_')}_{slug}_{idx:02d}_FULL"
            uid = f"B2_{cat_code.replace('-', '_')}_{slug}_{idx:02d}_UND"
            st_name, meter, inst, arr = STYLE_PROFILES[st]
            pr_f = make_b2_prompt(fid, st_name, meter, bpm, key, inst, harm, arr, mood)
            sanitize_check(fid, pr_f)
            tracks.append({
                "id": fid, "name": f"[B2] {cat_code} {sub_name} (Full)", "category": cat_code, "cueType": "Full Cue",
                "bpm": bpm, "key": key, "feel": f"{st_name.title()} — {sub_name}", "instruments": inst,
                "pairId": uid, "mp3Path": f"{folder}/{fid}.mp3", "alreadyDone": False, "prompt": pr_f
            })

            # Underscore keeps the EXACT same meter, key, tempo, and style color — just minimalist & sparse!
            pr_u = make_b2_prompt(
                uid, f"minimalist low-density {st_name}", meter, bpm, key, inst, harm,
                f"stripped-down sparse accompaniment version of {arr}, middle-register chords, wide open breathing space, restrained dynamics",
                f"subtle low-density {mood}"
            )
            sanitize_check(uid, pr_u)
            tracks.append({
                "id": uid, "name": f"[B2] {cat_code} {sub_name} (Underscore)", "category": cat_code, "cueType": "Underscore",
                "bpm": bpm, "key": key, "feel": f"Underscore {st_name.title()}", "instruments": inst,
                "pairId": fid, "mp3Path": f"{folder}/{uid}.mp3", "alreadyDone": False, "prompt": pr_u
            })

        if cat_code in ("CUE-04", "CUE-07", "CUE-08", "CUE-09", "CUE-10"):
            bid = f"B2_{cat_code.replace('-', '_')}_{slug}_BONUS"
            st_b = "WALTZ" if cat_code in ("CUE-04", "CUE-08") else ("DORIAN_VIBE" if cat_code == "CUE-07" else "SOLO_PIANO")
            st_name, meter, inst, arr = STYLE_PROFILES[st_b]
            pr_b = make_b2_prompt(bid, st_name, meter, 108 if st_b != "SOLO_PIANO" else 68, "F Major", inst, "rich expressive jazz harmony", arr, f"signature {cat_label.lower()} spotlight")
            sanitize_check(bid, pr_b)
            tracks.append({
                "id": bid, "name": f"[B2] {cat_code} {cat_label} — Signature {st_name.title()}", "category": cat_code, "cueType": "Full Cue",
                "bpm": 108 if st_b != "SOLO_PIANO" else 68, "key": "F Major", "feel": st_name.title(), "instruments": inst,
                "pairId": "", "mp3Path": f"{folder}/{bid}.mp3", "alreadyDone": False, "prompt": pr_b
            })

    # 4. Character Motifs B2 (24 tracks: 6 archetypes × 4 distinct styles/moods)
    char_b2 = [
        ("CURIOUS", "Curious Explorer", [("WALTZ", 132, "G Major"), ("BOSSA", 122, "C Major"), ("DORIAN_VIBE", 112, "D Dorian"), ("UPBEAT_SWING", 136, "F Major")]),
        ("SHY", "Shy Dreamer", [("SOLO_PIANO", 66, "Bb Major"), ("WALTZ", 96, "Eb Major"), ("DUO", 82, "F Major"), ("SLOW_6_8", 70, "G Minor / Bb Major")]),
        ("PLAYFUL", "Quirky Trickster", [("STRIDE_SHUFFLE", 144, "Bb Major"), ("BOSSA", 128, "C Major"), ("DORIAN_VIBE", 118, "G Dorian"), ("WALTZ", 140, "F Major")]),
        ("HELPER", "Warm Confidant", [("SLOW_6_8", 76, "F Major"), ("BOSSA", 110, "Eb Major"), ("DUO", 88, "Bb Major"), ("WALTZ", 114, "C Major")]),
        ("THINKER", "Earnest Thinker", [("SOLO_PIANO", 62, "D Minor"), ("SLOW_6_8", 68, "A Minor"), ("DORIAN_VIBE", 96, "E Dorian"), ("DUO", 74, "C Minor / Eb Major")]),
        ("ENSEMBLE", "Circle of Friends", [("UPBEAT_SWING", 134, "F Major"), ("BOSSA", 120, "G Major"), ("WALTZ", 128, "C Major"), ("STRIDE_SHUFFLE", 130, "Bb Major")]),
    ]
    for acode, alabel, variants in char_b2:
        for vidx, (st, bpm, key) in enumerate(variants, start=1):
            tid = f"B2_CHAR_{acode}_V{vidx}"
            st_name, meter, inst, arr = STYLE_PROFILES[st]
            pr = make_b2_prompt(tid, st_name, meter, bpm, key, inst, f"character-driven {key} jazz harmony", arr, f"{alabel.lower()} motif in {st_name}")
            sanitize_check(tid, pr)
            tracks.append({
                "id": tid, "name": f"[B2] CHAR {alabel} — {st_name.title()}", "category": "CHAR", "cueType": "Full Cue",
                "bpm": bpm, "key": key, "feel": st_name.title(), "instruments": inst,
                "pairId": "", "mp3Path": f"char/{tid}.mp3", "alreadyDone": False, "prompt": pr
            })

    # 5. Transitions & Stingers B2 (20 high-contrast stingers)
    trns_b2 = [
        ("WALTZ_SPIN", "3/4 Waltz Spin Tag", "WALTZ", 136, "F Major"),
        ("BOSSA_BREEZE", "Coastal Bossa Bridge", "BOSSA", 124, "C Major"),
        ("VIBE_SPARKLE", "Vibraphone Mystery Sparkle", "DORIAN_VIBE", 110, "G Dorian"),
        ("STRIDE_WINK", "Stride Piano Comic Wink", "STRIDE_SHUFFLE", 144, "Bb Major"),
        ("SOLO_SIGH", "Solo Minor Piano Sigh", "SOLO_PIANO", 64, "D Minor"),
        ("BLUES_NOD", "6/8 Warm Blues Cadence", "SLOW_6_8", 74, "F Major"),
        ("BASS_PLUCK", "Upright Bass Punchline", "DUO", 116, "C Major"),
        ("RIDE_SWING", "Upbeat Ride Cymbal Tag", "UPBEAT_SWING", 138, "G Major"),
        ("WINTER_CHIME", "Snowy 3/4 Chime Tag", "WALTZ", 124, "Eb Major"),
        ("CAFE_SIP", "Cafe Rimshot Transition", "BOSSA", 118, "Bb Major"),
        ("SLEUTH_STEP", "Detective Ostinato Bridge", "DORIAN_VIBE", 108, "D Dorian"),
        ("SHUFFLE_HOP", "Playful Shuffle Hop", "STRIDE_SHUFFLE", 140, "F Major"),
        ("DAWN_CHORD", "Quiet Dawn Solo Chord", "SOLO_PIANO", 60, "F Major"),
        ("DUSK_SWAY", "Evening 6/8 Sway Tag", "SLOW_6_8", 70, "Bb Major"),
        ("DUO_SMILE", "Piano-Bass Smile Cadence", "DUO", 104, "G Major"),
        ("MORNING_ZIP", "Crisp Morning Swing Bumper", "UPBEAT_SWING", 132, "C Major"),
        ("AUTUMN_TURN", "Nostalgic Waltz Turnaround", "WALTZ", 108, "Bb Major"),
        ("SUNSET_BOSSA", "Sunset Bossa Outro Tag", "BOSSA", 110, "Eb Major"),
        ("QUIET_VIBE", "Hushed Vibraphone Bell", "DORIAN_VIBE", 82, "F Major"),
        ("FINAL_BOW", "Jaunty Trio Curtain Bow", "STRIDE_SHUFFLE", 134, "F Major"),
    ]
    for tcode, tlabel, st, bpm, key in trns_b2:
        tid = f"B2_TRNS_{tcode}"
        st_name, meter, inst, arr = STYLE_PROFILES[st]
        pr = make_b2_prompt(tid, f"concise {st_name} transition", meter, bpm, key, inst, f"crisp {key} jazz turnaround", f"punchy transitional cadence featuring {arr}", tlabel.lower())
        sanitize_check(tid, pr)
        tracks.append({
            "id": tid, "name": f"[B2] TRNS {tlabel}", "category": "TRNS", "cueType": "Stinger",
            "bpm": bpm, "key": key, "feel": st_name.title(), "instruments": inst,
            "pairId": "", "mp3Path": f"trns/{tid}.mp3", "alreadyDone": False, "prompt": pr
        })

    # Assign audioRepo cleanly: first 150 -> warm-jazz-bgm-audio-2, next 150 -> warm-jazz-bgm-audio-3!
    assert len(tracks) == 300, f"Expected 300 Batch 2 tracks, got {len(tracks)}"
    for i, t in enumerate(tracks):
        t["audioRepo"] = "warm-jazz-bgm-audio-2" if i < 150 else "warm-jazz-bgm-audio-3"

    MANIFEST_PATH.write_text(json.dumps(tracks, ensure_ascii=False, indent=2), encoding="utf-8")
    if ASIDE_PWD.exists():
        (ASIDE_PWD / "batch2_manifest.json").write_text(json.dumps(tracks, ensure_ascii=False, indent=2), encoding="utf-8")

    done_cnt = sum(1 for t in tracks if t["alreadyDone"])
    print(f"Batch 2 Manifest generated: {len(tracks)} total ({done_cnt} pilots done, {len(tracks)-done_cnt} remaining). Repo split: 150 -> audio-2, 150 -> audio-3. All sanitized!")


if __name__ == "__main__":
    build_batch2()
