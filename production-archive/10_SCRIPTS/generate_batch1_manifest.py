import csv
import json
from pathlib import Path

ROOT = Path(r"<PROJECT_ROOT>")
MANIFEST_PATH = ROOT / "10_SCRIPTS" / "batch1_manifest.json"
REGISTER_CSV = ROOT / "00_PROJECT_ADMIN" / "TRACK_REGISTER.csv"

# Forbidden speech/narration trigger words (asserted absent from every prompt!)
FORBIDDEN = ["dialogue", "spoken", "narration", "narrator", "voice", "voices", "audio drama", "story", "stories", "lyrics", "vocal", "vocals", "singing", "speech"]


def sanitize_check(track_id: str, prompt: str):
    low = prompt.lower()
    for w in FORBIDDEN:
        if w in low:
            raise ValueError(f"Forbidden word '{w}' found in prompt for {track_id}: {prompt}")


def make_prompt(title: str, bpm: int, key: str, groove: str, mood: str, arrangement: str, instruments: str = "acoustic piano, warm upright bass, soft brushed jazz drums", extra: str = "") -> str:
    p = (
        f'Create a 100% pure acoustic instrumental jazz trio piece titled "{title}". '
        f"Musical identity: warm mid-century West Coast cool jazz ({instruments}), intimate small-room studio tone. "
        f"Tempo: {bpm} BPM, 4/4, {groove} in {key} with warm major 6/9, major 7, minor 7 and tasteful ii-V-I jazz harmonies. "
        f"Structure: clean immediate acoustic piano intro starting right at bar 1, smooth natural entry, continuous flow from start to final resolution. Never begin with an ending cadence, fade-out, or silence gap. "
        f"Mood: {mood}. Arrangement: {arrangement}. {extra}Pure acoustic instrumental music only."
    )
    return " ".join(p.split())


def build_manifest():
    tracks = []

    # 1. MAIN (6 tracks — 2 already done: MAIN_THEME_C & MAIN_THEME_DIALOGUE_V02)
    main_specs = [
        ("MAIN_THEME_C", "Quickstep Porch (MASTER THEME)", "Full Cue", 116, "F Major", "Playful Syncopated Swing", "MAIN_THEME_DIALOGUE_V02", "main/MAIN_THEME_C_v01.mp3", True, ""),
        ("MAIN_THEME_DIALOGUE_V02", "Quickstep Porch Underscore v02", "Underscore", 114, "F Major", "Low-Density Minimalist Swing", "MAIN_THEME_C", "main/MAIN_THEME_DIALOGUE_v02.mp3", True, ""),
        ("MAIN_THEME_ENDING_V02", "Quickstep Porch Ending v02", "Full Cue", 90, "F Major", "Warm Closing Swing Ballad", "", "main/MAIN_THEME_ENDING_v02.mp3", False,
         make_prompt("Quickstep Porch Ending v02", 90, "F Major", "relaxed gentle swing ballad", "warm nostalgic closing aftertaste, gentle smile", "lyrical acoustic piano melody, warm upright bass, soft brushed drums, natural lingering jazz turnaround")),
        ("MAIN_THEME_LOGO_V02", "Quickstep Porch Short Logo v02", "Stinger", 116, "F Major", "Crisp Signature Swing Stinger", "", "main/MAIN_THEME_LOGO_v02.mp3", False,
         make_prompt("Quickstep Porch Short Logo v02", 116, "F Major", "crisp playful medium swing", "bright signature theme charm", "concise 4-to-6 note acoustic piano motif with nimble upright bass pickup and tidy brushed drum cadence")),
        ("MAIN_THEME_MORNING_V02", "Quickstep Porch Morning Light", "Full Cue", 112, "Bb Major", "Bright Light Medium Swing", "MAIN_THEME_MORNING_UND", "main/MAIN_THEME_MORNING_v02.mp3", False,
         make_prompt("Quickstep Porch Morning Light", 112, "Bb Major", "sunny light medium swing", "fresh optimistic morning warmth, playful innocence", "bright lyrical piano motif, buoyant walking upright bass, crisp brushed snare and soft ride cymbal")),
        ("MAIN_THEME_MORNING_UND", "Quickstep Porch Morning Light (Underscore)", "Underscore", 112, "Bb Major", "Sparse Morning Swing", "MAIN_THEME_MORNING_V02", "main/MAIN_THEME_MORNING_UND_v02.mp3", False,
         make_prompt("Quickstep Porch Morning Light Underscore", 112, "Bb Major", "light medium swing", "warm airy morning calm", "low-density minimalist accompaniment with sparse middle-register piano chords, calm walking bass, ultra-light brushes")),
    ]
    for tid, name, ctype, bpm, key, feel, pair, mp3, done, pr in main_specs:
        if pr:
            sanitize_check(tid, pr)
        tracks.append({
            "id": tid, "name": name, "category": "MAIN", "cueType": ctype, "bpm": bpm, "key": key,
            "feel": feel, "instruments": "Acoustic Piano; Upright Bass; Brushed Drums",
            "pairId": pair, "mp3Path": mp3, "alreadyDone": done, "prompt": pr
        })

    # 2. 10 Core Scene Categories × 25 tracks = 250 tracks
    cat_defs = [
        ("CUE-01", "DAILY_LIFE", "Daily Life", 104, "F Major", "light medium swing", "warm comfortable everyday motion", [
            ("Morning Sidewalk", 104, "F Major", "sunny morning stroll, cheerful ease"),
            ("Corner Cafe Table", 98, "Bb Major", "cozy neighborhood coffee shop warmth"),
            ("After School Walk", 108, "C Major", "relaxed afternoon walk home, lighthearted charm"),
            ("Sunny Kitchen", 110, "F Major", "bright domestic comfort, gentle playful rhythm"),
            ("Errands in Town", 114, "G Major", "lively casual movement, friendly curiosity"),
            ("Breezy Park Bench", 100, "Eb Major", "peaceful outdoor breeze, easygoing smile"),
            ("Neighborhood Bicycle", 116, "F Major", "buoyant carefree momentum, light bounce"),
            ("Rainy Window Coffee", 96, "Bb Major", "soft cozy indoor shelter, calm warmth"),
            ("Sunday Newspaper", 102, "C Major", "unhurried weekend leisure, warm contentment"),
            ("Evening Porch Light", 98, "F Major", "gentle dusk settling in, cozy familiarity"),
        ]),
        ("CUE-02", "COMEDY", "Comedy & Mischief", 132, "F Major", "playful syncopated swing", "witty innocent jazz humor", [
            ("Tip-Toe Cookie Jar", 128, "F Major", "sneaky playful mischief, witty syncopation"),
            ("Mixed-Up Notes", 134, "Bb Major", "lighthearted confusion, cheeky piano-bass banter"),
            ("Bouncing Hat", 138, "C Major", "jaunty comedic bounce, crisp staccato accents"),
            ("Clever Excuse", 126, "G Major", "sly innocent wit, playful rhythmic hesitations"),
            ("Clumsy Shortcut", 136, "F Major", "quirky energetic tumble, charming recovery"),
            ("Backyard Scheme", 130, "Bb Major", "mischievous planning, upbeat jazz groove"),
            ("Double Take", 132, "Eb Major", "surprised playful humor, witty short rests"),
            ("Silly Bet", 140, "F Major", "lively spirited teasing, crisp swing pulse"),
            ("Lost Shoelace", 128, "C Major", "endearing everyday goofiness, light bounce"),
            ("Smiling Prank", 134, "F Major", "warm cheeky payoff, jaunty jazz turnaround"),
        ]),
        ("CUE-03", "MELANCHOLY", "Melancholy", 76, "D Minor / F Major", "slow tender jazz ballad", "quiet bittersweet loneliness with hope", [
            ("Empty Swing Set", 74, "D Minor", "quiet afternoon solitude, gentle bittersweet warmth"),
            ("Missed Bus", 78, "G Minor", "small disappointment, tender resilient hope"),
            ("Fading Sunlight", 72, "C Minor / Eb Major", "soft dusk wistfulness, warm harmonic comfort"),
            ("Quiet Apology", 80, "F Minor / Ab Major", "sincere vulnerability, gentle longing"),
            ("Left Behind", 70, "D Minor", "delicate loneliness, spacious acoustic warmth"),
            ("Grey Afternoon", 76, "A Minor / C Major", "overcast reflection, subtle comforting glow"),
            ("Unfinished Letter", 74, "G Minor", "pensive bittersweet ache, unhurried tenderness"),
            ("Cold Teacup", 68, "D Minor", "still quiet sadness, warm major sixth resolution"),
            ("Walking Alone", 82, "E Minor / G Major", "gentle solitary steps, quiet dignity"),
            ("Soft Sigh", 72, "C Minor / Eb Major", "peaceful acceptance, tender warm afterglow"),
        ]),
        ("CUE-04", "FRIENDSHIP", "Friendship & Warmth", 92, "Bb Major", "relaxed gentle swing", "reassuring warmth and companionship", [
            ("Shared Umbrella", 90, "Bb Major", "cozy companionship, warm reassuring comfort"),
            ("Old Friends Laughing", 96, "F Major", "easy familiarity, heartfelt warm smile"),
            ("Helping Hand", 88, "Eb Major", "sincere kindness, supportive steady pulse"),
            ("Porch Swing Together", 84, "C Major", "peaceful closeness, gentle tender swing"),
            ("Making Up", 92, "F Major", "warm reconciliation, hopeful major seventh glow"),
            ("Warm Muffins", 98, "G Major", "homey generosity, cheerful gentle bounce"),
            ("Side by Side", 86, "Bb Major", "loyal quiet companionship, balanced trio interplay"),
            ("Good News", 102, "F Major", "bright shared happiness, warm celebratory ease"),
            ("Kind Advice", 88, "C Major", "calm encouraging wisdom, warm middle-register piano"),
            ("Homecoming Hug", 94, "Eb Major", "deeply comforting warmth, rich major 6/9 harmony"),
        ]),
        ("CUE-05", "CURIOSITY", "Curiosity & Mystery", 106, "F Major / D Minor", "repeating jazz ostinato swing", "playful everyday curiosity and small discovery", [
            ("Attic Key", 104, "D Minor / F Major", "intriguing small secret, playful repeating motif"),
            ("Map in the Pocket", 108, "G Minor / Bb Major", "curious exploration, light rhythmic pauses"),
            ("Footprints in Sand", 102, "A Minor / C Major", "gentle detective curiosity, subtle harmonic twist"),
            ("Hidden Drawer", 110, "D Minor / F Major", "playful suspense without fear, crisp trio groove"),
            ("Strange Postcard", 106, "C Minor / Eb Major", "whimsical puzzle, repeating piano ostinato"),
            ("Quiet Clue", 100, "G Minor", "thoughtful intrigue, soft walking upright bass"),
            ("Locked Garden Gate", 112, "D Minor / F Major", "eager curiosity, buoyant syncopated inquiry"),
            ("Ticking Pocketwatch", 108, "A Minor / C Major", "steady curious pulse, clever chromatic passing chords"),
            ("Secret Shortcut", 114, "F Major", "playful discovery, lively inquisitive bounce"),
            ("Tiny Discovery", 104, "Bb Major", "delighted realization, warm resolving curiosity"),
        ]),
        ("CUE-06", "NOSTALGIA", "Nostalgia", 84, "Bb Major", "soft warm jazz ballad", "peaceful bittersweet childhood memory", [
            ("Summer Polaroid", 82, "Bb Major", "sun-faded afternoon memory, warm descending melody"),
            ("Old Treehouse", 86, "F Major", "fond childhood recollection, gentle bittersweet glow"),
            ("Autumn Leaves Drift", 78, "Eb Major", "crisp golden nostalgia, unhurried lyricism"),
            ("Grandfather Clock", 80, "C Major", "timeless family warmth, tender major/minor sway"),
            ("Bicycle Bell Echo", 88, "G Major", "distant cheerful memory, warm acoustic bloom"),
            ("Scrapbook Pages", 76, "F Major", "quiet sentimental warmth, spacious phrasing"),
            ("First Snowfall", 84, "Bb Major", "wondrous hushed memory, delicate sparkling touch"),
            ("Corner Bakery Scent", 90, "C Major", "comforting familiar past, gentle lyrical swing"),
            ("Golden Dusk", 74, "Eb Major", "peaceful twilight reflection, warm nostalgic cadence"),
            ("Remembering Home", 82, "F Major", "deep affectionate nostalgia, sincere piano warmth"),
        ]),
        ("CUE-07", "AWKWARD", "Awkward Moment", 98, "F Major", "sparse syncopated swing", "witty understated hesitation and quirky pause", [
            ("Wrong Name", 96, "F Major", "sheepish hesitation, sparse syncopated piano chords"),
            ("Long Pause", 92, "C Major", "humorous quiet silence, tiny upright-bass answers"),
            ("Shuffling Feet", 100, "Bb Major", "shy fidgeting charm, irregular witty rests"),
            ("Unexpected Knock", 104, "G Major", "mildly flustered wit, playful off-beat piano"),
            ("Spilled Lemonade", 106, "F Major", "cute everyday clumsiness, light understated humor"),
            ("Sideways Glance", 94, "Eb Major", "cautious amused pause, dry clever jazz comping"),
            ("Forgetting the Punchline", 98, "C Major", "endearing trailing off, sparse piano punctuation"),
            ("Stuck Zipper", 102, "Bb Major", "minor comic struggle, light staccato bass replies"),
            ("Polite Cough", 90, "F Major", "gentle social awkwardness, airy minimalist swing"),
            ("Changing the Subject", 108, "G Major", "breezy cheerful recovery, tidy smiling turnaround"),
        ]),
        ("CUE-08", "ADVENTURE", "Adventure", 122, "F Major", "lively light swing", "bright everyday small adventure and anticipation", [
            ("Trailhead Morning", 120, "F Major", "eager anticipation, bright ascending piano motif"),
            ("Paper Boat Race", 126, "C Major", "playful spirited race, nimble walking upright bass"),
            ("Tree-Lined Hill", 118, "Bb Major", "curious upbeat climb, buoyant West Coast swing"),
            ("Train Platform", 124, "G Major", "exciting small journey, lively brushed ride pulse"),
            ("Finding the Creek", 122, "Eb Major", "fresh joyful discovery, sparkling acoustic piano"),
            ("Kite in the Wind", 128, "F Major", "soaring carefree joy, energetic light swing"),
            ("New Neighborhood", 116, "C Major", "wide-eyed exploration, friendly forward motion"),
            ("Lantern Walk", 120, "Bb Major", "cozy dusk expedition, steady curious swing"),
            ("Treasure Map", 130, "F Major", "spirited playful quest, syncopated piano-bass bounce"),
            ("Over the Bridge", 124, "G Major", "triumphant small milestone, warm sunny resolution"),
        ]),
        ("CUE-09", "REFLECTION", "Quiet Reflection", 68, "F Major", "sparse slow piano trio", "calm intimate contemplation and wide breathing space", [
            ("Window at Dawn", 66, "F Major", "hushed early morning stillness, gentle hope"),
            ("Quiet Library", 70, "Bb Major", "peaceful concentration, soft warm chord voicings"),
            ("Counting Stars", 64, "Eb Major", "serene night wonder, wide open harmonic space"),
            ("Deep Breath", 68, "C Major", "calming clarity, tender unhurried acoustic piano"),
            ("After the Rain", 72, "G Major", "fresh quiet relief, subtle warm bass sustain"),
            ("Notebook Margin", 66, "F Major", "thoughtful daydreaming, delicate minimalist touch"),
            ("Evening Tea", 70, "Bb Major", "cozy solitary peace, warm middle-register chords"),
            ("Quiet Promise", 64, "C Major", "sincere gentle resolve, soft major seventh bloom"),
            ("Moonlit Hallway", 62, "D Minor / F Major", "hushed late-night calm, whisper-soft acoustics"),
            ("Peaceful Mind", 74, "F Major", "contented quiet stillness, warm gentle resolution"),
        ]),
        ("CUE-10", "CLOSING", "Closing & Resolution", 90, "F Major", "warm gentle closing swing", "heartwarming wrap-up and lingering smile", [
            ("End of a Good Day", 90, "F Major", "warm contented wrap-up, lingering gentle smile"),
            ("Porch Lights Off", 84, "Bb Major", "peaceful bedtime calm, tender closing cadence"),
            ("Walking Home Together", 94, "C Major", "affectionate resolution, relaxed friendly swing"),
            ("Tomorrow Again", 98, "G Major", "optimistic warm farewell, buoyant gentle turnaround"),
            ("Curtain Smile", 88, "Eb Major", "classic warm finale, lyrical acoustic piano resolution"),
            ("Soft Goodnight", 80, "F Major", "cozy serene closing ballad, warm major 6/9 ending"),
            ("Lessons Learned", 92, "Bb Major", "thoughtful warm closure, sincere trio harmony"),
            ("Sunny Credits", 104, "F Major", "upbeat charming outro swing, smiling brass-free trio"),
            ("Last Cup of Cocoa", 86, "C Major", "intimate comforting finish, delicate brushed fade"),
            ("Warm Aftertaste", 88, "F Major", "memorable heartfelt resolution echoing Quickstep Porch warmth"),
        ]),
    ]

    special_flavors = [
        ("DUO", "Piano & Bass Duo", "acoustic piano and warm upright bass duo (no drums)", "intimate conversational duo interplay"),
        ("SOLO", "Solo Acoustic Piano", "solo warm acoustic jazz piano only (no bass, no drums)", "pure lyrical solo piano intimacy"),
        ("VIBE", "Subtle Vibraphone Color", "acoustic piano, upright bass, soft brushed drums, and subtle gentle vibraphone accents", "dreamy nostalgic sparkle with subtle vibraphone"),
        ("BOSSA", "Gentle Bossa Inflection", "acoustic piano, warm upright bass, and soft brushed Latin-jazz bossa percussion", "breezy West Coast bossa-nova rhythmic color"),
        ("SHUFFLE", "Light Brushed Shuffle", "acoustic piano, walking upright bass, and light brushed jazz shuffle drums", "buoyant playful mid-century shuffle bounce"),
    ]

    for cat_code, slug, cat_label, base_bpm, base_key, base_groove, base_mood, sub_moods in cat_defs:
        folder = cat_code.lower()
        # 10 pairs = 20 tracks (Full + Underscore)
        for idx, (sub_name, bpm, key, mood) in enumerate(sub_moods, start=1):
            num = f"{idx:03d}"
            full_id = f"{cat_code.replace('-', '_')}_{slug}_{num}_FULL"
            und_id = f"{cat_code.replace('-', '_')}_{slug}_{num}_UND"
            # Reuse our 2 already-verified pilot v02 tracks!
            if cat_code == "CUE-01" and idx == 1:
                tracks.append({
                    "id": "CUE_01_DAILY_LIFE_FULL_V02", "name": f"{cat_code} Daily Life 01: {sub_name} (Full)",
                    "category": cat_code, "cueType": "Full Cue", "bpm": 104, "key": "F Major",
                    "feel": "Sunny Light Medium Swing", "instruments": "Acoustic Piano; Upright Bass; Brushed Drums",
                    "pairId": und_id, "mp3Path": "cue-01/CUE_01_DAILY_LIFE_FULL_v02.mp3", "alreadyDone": True, "prompt": ""
                })
                full_id_ref = "CUE_01_DAILY_LIFE_FULL_V02"
            elif cat_code == "CUE-03" and idx == 1:
                tracks.append({
                    "id": "CUE_03_MELANCHOLY_FULL_V02", "name": f"{cat_code} Melancholy 01: {sub_name} (Full)",
                    "category": cat_code, "cueType": "Full Cue", "bpm": 76, "key": "D Minor / F Major",
                    "feel": "Slow Tender Jazz Ballad", "instruments": "Acoustic Piano; Upright Bass; Brushed Drums",
                    "pairId": und_id, "mp3Path": "cue-03/CUE_03_MELANCHOLY_FULL_v02.mp3", "alreadyDone": True, "prompt": ""
                })
                full_id_ref = "CUE_03_MELANCHOLY_FULL_V02"
            else:
                pr_full = make_prompt(
                    f"{cat_code} {sub_name} (Full)", bpm, key, base_groove, mood,
                    "memorable original 4-to-6 note acoustic piano motif, warm walking upright bass, soft brushed jazz drums"
                )
                sanitize_check(full_id, pr_full)
                tracks.append({
                    "id": full_id, "name": f"{cat_code} {cat_label} {idx:02d}: {sub_name} (Full)",
                    "category": cat_code, "cueType": "Full Cue", "bpm": bpm, "key": key,
                    "feel": base_groove.title(), "instruments": "Acoustic Piano; Upright Bass; Brushed Drums",
                    "pairId": und_id, "mp3Path": f"{folder}/{full_id}.mp3", "alreadyDone": False, "prompt": pr_full
                })
                full_id_ref = full_id

            pr_und = make_prompt(
                f"{cat_code} {sub_name} (Underscore)", bpm, key, base_groove, f"calm low-density {mood}",
                "minimalist sparse middle-register piano chord comping, calm restrained upright bass, ultra-light brushed snare, wide open harmonic space"
            )
            sanitize_check(und_id, pr_und)
            tracks.append({
                "id": und_id, "name": f"{cat_code} {cat_label} {idx:02d}: {sub_name} (Underscore)",
                "category": cat_code, "cueType": "Underscore", "bpm": bpm, "key": key,
                "feel": f"Low-Density {base_groove.title()}", "instruments": "Acoustic Piano; Upright Bass; Brushed Drums",
                "pairId": full_id_ref, "mp3Path": f"{folder}/{und_id}.mp3", "alreadyDone": False, "prompt": pr_und
            })

        # 5 special arrangement flavors per category (tracks 21..25)
        for f_code, f_label, f_inst, f_arr in special_flavors:
            fid = f"{cat_code.replace('-', '_')}_{slug}_{f_code}"
            pr_f = make_prompt(
                f"{cat_code} {cat_label} — {f_label}", base_bpm, base_key, base_groove, base_mood,
                f_arr, instruments=f_inst
            )
            sanitize_check(fid, pr_f)
            tracks.append({
                "id": fid, "name": f"{cat_code} {cat_label} ({f_label})",
                "category": cat_code, "cueType": "Full Cue", "bpm": base_bpm, "key": base_key,
                "feel": f_label, "instruments": f_inst,
                "pairId": "", "mp3Path": f"{folder}/{fid}.mp3", "alreadyDone": False, "prompt": pr_f
            })

    # 3. Character Archetype Motifs (CHAR — 24 tracks: 6 archetypes × 2 moods × Full/Underscore)
    archetypes = [
        ("CURIOUS", "Curious Explorer", 114, "F Major", "short ascending piano motif, light syncopation", "playful bright curiosity", "quiet thoughtful wonder"),
        ("SHY", "Shy Dreamer", 86, "Bb Major", "delicate cautious middle-register piano phrases, gentle dynamics", "sweet bashful warmth", "tender quiet longing"),
        ("PLAYFUL", "Quirky Trickster", 132, "C Major", "crisp staccato motif, unexpected rests, piano-bass banter", "cheeky joyful wit", "sly tiptoeing mischief"),
        ("HELPER", "Warm Confidant", 94, "Eb Major", "stable comforting harmony, lyrical descending piano melody", "reassuring kindness", "calm supportive steadiness"),
        ("THINKER", "Earnest Thinker", 76, "D Minor / F Major", "unhurried thoughtful melody, generous rests, soft minor color", "sincere deep contemplation", "hopeful gentle resolve"),
        ("ENSEMBLE", "Circle of Friends", 110, "G Major", "interlocking cheerful motifs trading between piano and upright bass", "lively group camaraderie", "warm cozy togetherness"),
    ]
    for acode, alabel, bpm, key, motif_desc, mood1, mood2 in archetypes:
        for m_idx, m_text in enumerate([mood1, mood2], start=1):
            fid = f"CHAR_{acode}_M{m_idx}_FULL"
            uid = f"CHAR_{acode}_M{m_idx}_UND"
            pr_cf = make_prompt(f"Character Motif: {alabel} {m_idx} (Full)", bpm, key, "light medium swing", m_text, motif_desc)
            pr_cu = make_prompt(f"Character Motif: {alabel} {m_idx} (Underscore)", bpm, key, "light medium swing", f"low-density {m_text}", f"sparse middle-register chord variation of {motif_desc}, calm bass, ultra-soft brushes")
            sanitize_check(fid, pr_cf)
            sanitize_check(uid, pr_cu)
            tracks.append({"id": fid, "name": f"CHAR {alabel} — Mood {m_idx} (Full)", "category": "CHAR", "cueType": "Full Cue", "bpm": bpm, "key": key, "feel": m_text.title(), "instruments": "Acoustic Piano; Upright Bass; Brushed Drums", "pairId": uid, "mp3Path": f"char/{fid}.mp3", "alreadyDone": False, "prompt": pr_cf})
            tracks.append({"id": uid, "name": f"CHAR {alabel} — Mood {m_idx} (Underscore)", "category": "CHAR", "cueType": "Underscore", "bpm": bpm, "key": key, "feel": f"Underscore {m_text.title()}", "instruments": "Acoustic Piano; Upright Bass; Brushed Drums", "pairId": fid, "mp3Path": f"char/{uid}.mp3", "alreadyDone": False, "prompt": pr_cu})

    # 4. Transitions & Stingers (TRNS — 20 tracks)
    trns_specs = [
        ("SUNNY_OPEN", "Sunny Morning Bumper", 116, "F Major", "bright playful 4-note pickup"),
        ("COZY_BRIDGE", "Cozy Scene Bridge", 104, "Bb Major", "warm smooth transition cadence"),
        ("WITTY_BUTTON", "Witty Comedic Button", 132, "C Major", "crisp cheeky syncopated punchline"),
        ("GENTLE_FADE", "Gentle Dusk Bridge", 84, "Eb Major", "tender descending piano sigh"),
        ("CURIOUS_PING", "Curious Question Tag", 108, "D Minor / F Major", "playful unresolved harmonic lift"),
        ("WARM_TURN", "Warm Jazz Turnaround", 112, "F Major", "classic smiling ii-V-I turnaround"),
        ("SHY_PAUSE", "Shy Hesitation Tag", 94, "Bb Major", "sparse piano-bass wink"),
        ("UPBEAT_HOP", "Upbeat Town Hop", 124, "G Major", "buoyant brisk transitional motif"),
        ("QUIET_CHIME", "Quiet Twilight Chime", 72, "F Major", "soft acoustic piano + subtle vibraphone shimmer"),
        ("HAPPY_RESOLVE", "Happy Episode Tag", 96, "F Major", "satisfying warm closing chord"),
        ("COFFEE_BREAK", "Coffee Break Interlude", 102, "C Major", "breezy relaxed 8-bar transition"),
        ("RAIN_DROP", "Rainy Afternoon Tag", 78, "G Minor / Bb Major", "delicate tender minor-to-major shift"),
        ("BICYCLE_RING", "Bicycle Ride Bumper", 120, "F Major", "cheerful rolling piano cadence"),
        ("SECRET_WINK", "Secret Wink Stinger", 110, "A Minor / C Major", "mischievous light tip-toe phrase"),
        ("FRIENDLY_NOD", "Friendly Nod Bridge", 92, "Eb Major", "reassuring warm chord swell"),
        ("DAYDREAM_DRIFT", "Daydream Drift Tag", 76, "Bb Major", "airy floating major 9 piano cadence"),
        ("PLAYFUL_STUMBLE", "Playful Stumble Tag", 128, "F Major", "cute off-beat comedic recovery"),
        ("AUTUMN_BREEZE", "Autumn Breeze Bridge", 86, "C Major", "nostalgic warm descending triad"),
        ("NEW_CHAPTER", "New Chapter Stinger", 114, "G Major", "optimistic ascending piano intro tag"),
        ("FINAL_SMILE", "Final Smile Cadence", 88, "F Major", "warm lingering acoustic trio resolution"),
    ]
    for tcode, tlabel, bpm, key, desc in trns_specs:
        tid = f"TRNS_{tcode}"
        pr_t = make_prompt(f"Transition: {tlabel}", bpm, key, "crisp light swing", desc, f"concise punchy scene bridge featuring {desc}, clean bar-1 start and tidy cadence")
        sanitize_check(tid, pr_t)
        tracks.append({"id": tid, "name": f"TRNS {tlabel}", "category": "TRNS", "cueType": "Stinger", "bpm": bpm, "key": key, "feel": desc.title(), "instruments": "Acoustic Piano; Upright Bass; Brushed Drums", "pairId": "", "mp3Path": f"trns/{tid}.mp3", "alreadyDone": False, "prompt": pr_t})

    assert len(tracks) == 300, f"Expected 300 tracks, got {len(tracks)}"
    with open(MANIFEST_PATH, "w", encoding="utf-8") as f:
        json.dump(tracks, f, ensure_ascii=False, indent=2)

    done_cnt = sum(1 for t in tracks if t["alreadyDone"])
    print(f"Manifest generated: {len(tracks)} total tracks ({done_cnt} already done, {len(tracks) - done_cnt} remaining). All 300 prompts passed sanitization!")


if __name__ == "__main__":
    build_manifest()
