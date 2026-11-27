#!/usr/bin/env python3
"""news-image-20261127 entry: photo-mosaic grid of 27 November 2026 world news.

Draws entry.png (1024x1024, <= 1 MiB): a masthead naming the day, one large
lead tile for the top story (two Italians killed in an Iranian drone strike
in Kuwait), and 37 further colour-coded tiles, one per story, across 6
continents plus science. Stdlib + PIL only. Deterministic: same bytes every run.
"""

import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024

# ---------------------------------------------------------------- palette
NAVY = (11, 31, 58)
NAVY2 = (16, 45, 82)
GOLD = (212, 175, 55)
WHITE = (255, 255, 255)
INK = (24, 28, 36)
GREY = (92, 99, 112)
PAPER = (247, 246, 242)
TILE_BG = (255, 255, 255)
LEAD_BG = (255, 241, 240)
LEAD_BAR = (178, 34, 34)

CONTINENT = {
    "NORTH AMERICA": (37, 99, 235),
    "EUROPE": (124, 58, 237),
    "ASIA": (220, 38, 38),
    "MIDDLE EAST": (234, 88, 12),
    "AFRICA": (22, 163, 74),
    "SOUTH AMERICA": (13, 148, 136),
    "OCEANIA": (2, 132, 199),
    "SCIENCE": (180, 83, 9),
}

# ---------------------------------------------------------------- stories
# (continent, headline, summary) -- all 38 CORE stories, reported 27 Nov 2026.
LEAD = (
    "ASIA",
    "TWO ITALIANS KILLED IN KUWAIT DRONE STRIKE",
    "An Iranian drone attack in Kuwait kills two Italians; Tehran denies "
    "responsibility. The day's top story.",
)

STORIES = [
    ("NORTH AMERICA", "NOR'EASTER BATTERS US EAST COAST",
     "Thanksgiving storm cuts power to 250,000+ in the East."),
    ("NORTH AMERICA", "COURT: FCC VIOLATED ABC'S FREE SPEECH",
     "A judge rules the regulator overstepped against ABC."),
    ("NORTH AMERICA", "TRUMP URGES PUTIN TO 'PULL BACK'",
     "President asks Putin to ease aggression in Europe."),
    ("NORTH AMERICA", "MUSK: TWO SPACEX SHARES PER CHILD",
     "Elon Musk says every US child will get two SpaceX shares."),
    ("NORTH AMERICA", "US ARMY DETONATES IOWA EXPLOSIVES",
     "Army destroys a lead-based explosives stockpile in Iowa."),
    ("NORTH AMERICA", "APPLE ENTERS THE AI AGENT RACE",
     "Apple takes on OpenAI, Anthropic and Meta."),
    ("EUROPE", "UK MIGRATION LOWEST SINCE 1997",
     "Net migration falls to its lowest since 1997."),
    ("EUROPE", "DEPARDIEU TO FACE RAPE TRIAL",
     "Court orders trial over an alleged 2018 rape."),
    ("EUROPE", "TANKER CAPSIZES OFF IBIZA, ONE DEAD",
     "Diesel tanker carrying up to 7,000 tonnes capsizes."),
    ("EUROPE", "LILLE END BAYERN'S UNBEATEN RUN",
     "LOSC Lille hand Bayern a first defeat of the season, 2-1."),
    ("EUROPE", "EU LEADERS WEIGH UKRAINE AID",
     "Leaders discuss financial aid for Ukraine."),
    ("EUROPE", "UK TO PAY FEE FOR EU DEALS",
     "Britain agrees a 'participation' fee to deliver EU deals."),
    ("EUROPE", "FRANCE'S MAINSTREAM FACES DEBACLE",
     "No clear candidate as the centre risks collapse."),
    ("ASIA", "MARATHON DRAW IN CHESS TITLE MATCH",
     "Gukesh and Sindarov draw Game 3; level at 1.5-1.5."),
    ("ASIA", "KIM VOWS MORE NUCLEAR WEAPONS",
     "North Korea's leader pledges a bigger arsenal."),
    ("ASIA", "FIRE AT BANGKOK OIL REFINERY",
     "Massive blaze injures several; Bangchak shuts all units."),
    ("ASIA", "INDIA TOP COURT ON PMLA ATTACHMENTS",
     "Courts need a judicial member to confirm attachments."),
    ("ASIA", "COURT BLOCKS ANAND MOHAN RELEASE",
     "Supreme Court quashes the ex-MP's premature release."),
    ("ASIA", "INDIA BOOSTS EQUIPMENT OUTPUT",
     "Cabinet approves an Rs 11,000 crore manufacturing scheme."),
    ("ASIA", "SRI LANKA A REACH ASIA CUP FINAL",
     "Sri Lanka A beat India A to reach the Rising Stars final."),
    ("ASIA", "INDIA-CHINA BORDER 'GENERALLY STABLE'",
     "Beijing: border situation remains generally stable."),
    ("ASIA", "400,000-GUEST WEDDING IN INDIA",
     "Politician facing murder charges hosts a huge wedding."),
    ("ASIA", "MECCA-ALLIANCE TALKS IN ISLAMABAD",
     "Pakistan, Saudi Arabia and Turkey meet 27-28 Nov."),
    ("MIDDLE EAST", "HAMAS WEIGHS GAZA RESPONSE",
     "Israel kills 10 people in Gaza; Hamas weighs its response."),
    ("MIDDLE EAST", "SHIN BET 'TORTURES FOR CONFESSIONS'",
     "Rights group says Shin Bet tortures Palestinians."),
    ("MIDDLE EAST", "IRAQ BLOCKS TWO KURDISTAN CROSSINGS",
     "Baghdad closes crossings adjacent to Syria and Iran."),
    ("AFRICA", "300+ RUSSIANS KILLED BACKING MALI JUNTA",
     "More than 300 Russians killed as Moscow backs Mali's junta."),
    ("AFRICA", "RAMAPHOSA WINS IMPEACHMENT BID",
     "President wins court bid to overturn impeachment report."),
    ("AFRICA", "DRC EBOLA PASSES 12,000 CASES",
     "Epidemic passes 12,000 cases and more than 5,900 deaths."),
    ("SOUTH AMERICA", "US, QATAR TO AID VENEZUELA ARREARS",
     "Bridge loans help Venezuela clear bank arrears."),
    ("SOUTH AMERICA", "ARGENTINA AXES 2027 PRIMARIES",
     "Senate suspends primaries; central-bank funding barred."),
    ("OCEANIA", "NZ ELECTION: SLIM COALITION MAJORITY",
     "Final results revealed; 400,000 special votes decide it."),
    ("OCEANIA", "BARRETT TO CAPTAIN ALL BLACKS",
     "Geordie Barrett to lead New Zealand for the first time."),
    ("OCEANIA", "SINNER OUT OF AUSTRALIAN OPEN 2027",
     "Jannik Sinner withdraws with a knee injury."),
    ("OCEANIA", "NZ v INDIA 2ND TEST BEGINS",
     "Second Test in Christchurch; Gurnoor Brar debuts."),
    ("OCEANIA", "BLACK FRIDAY WARNING IN NZ",
     "One in three retailers upping sales, Consumer NZ warns."),
    ("SCIENCE", "A GIANT PLANET BEYOND NEPTUNE?",
     "New evidence raises the possibility of a giant planet."),
]

# ---------------------------------------------------------------- fonts
_DEJAVU = "/usr/share/fonts/truetype/dejavu/"
_FONT_PATHS = {
    "bold": [_DEJAVU + "DejaVuSans-Bold.ttf"],
    "reg": [_DEJAVU + "DejaVuSans.ttf"],
}


def _font(kind, size):
    for path in _FONT_PATHS[kind]:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default(size=size)


def _wrap(draw, text, font, width):
    """Greedy word wrap to pixel width; returns list of lines."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        if not words:
            lines.append("")
            continue
        cur = words[0]
        for word in words[1:]:
            trial = cur + " " + word
            if draw.textlength(trial, font=font) <= width:
                cur = trial
            else:
                lines.append(cur)
                cur = word
        lines.append(cur)
    return lines


def _fit_lines(draw, text, font, width, max_lines):
    """Wrap text, truncate with ellipsis to max_lines."""
    lines = _wrap(draw, text, font, width)
    if len(lines) <= max_lines:
        return lines
    lines = lines[:max_lines]
    while lines and draw.textlength(lines[-1] + "...", font=font) > width:
        lines[-1] = lines[-1][:-1].rstrip()
    lines[-1] = lines[-1] + "..."
    return lines


# ---------------------------------------------------------------- drawing
def draw_image():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ------------------------------------------------------
    d.rectangle([0, 0, W, 92], fill=NAVY)
    d.rectangle([0, 92, W, 95], fill=GOLD)
    f_title = _font("bold", 44)
    f_date = _font("bold", 21)
    f_sub = _font("reg", 13)
    d.text((W // 2, 12), "THE WORLD IN 38 FRAMES", font=f_title,
           fill=WHITE, anchor="ma")
    d.text((W // 2, 60), "FRIDAY 27 NOVEMBER 2026", font=f_date,
           fill=GOLD, anchor="ma")
    d.text((W - 16, 14), "38 STORIES", font=_font("bold", 13),
           fill=GOLD, anchor="ra")
    d.text((W - 16, 32), "6 CONTINENTS", font=_font("bold", 13),
           fill=WHITE, anchor="ra")
    d.text((16, 14), "ONE DAY", font=_font("bold", 13),
           fill=GOLD, anchor="la")
    d.text((16, 32), "ONE IMAGE", font=_font("bold", 13),
           fill=WHITE, anchor="la")

    # ---- lead tile -----------------------------------------------------
    lx, ly, lw, lh = 8, 103, W - 16, 110
    d.rounded_rectangle([lx, ly, lx + lw, ly + lh], radius=8, fill=LEAD_BG,
                        outline=LEAD_BAR, width=2)
    d.rectangle([lx + 8, ly, lx + 14, ly + lh], fill=LEAD_BAR)
    f_tag = _font("bold", 12)
    f_lead_head = _font("bold", 27)
    f_lead_sum = _font("reg", 16)
    d.text((lx + 28, ly + 10), "TOP STORY  -  ASIA", font=f_tag, fill=LEAD_BAR)
    d.text((lx + lw - 12, ly + 10), "01 / 38", font=f_tag, fill=GREY, anchor="ra")
    head_lines = _fit_lines(d, LEAD[1], f_lead_head, lw - 56, 1)
    d.text((lx + 28, ly + 30), head_lines[0], font=f_lead_head, fill=INK)
    sum_lines = _fit_lines(d, LEAD[2], f_lead_sum, lw - 56, 2)
    y = ly + 66
    for line in sum_lines:
        d.text((lx + 28, y), line, font=f_lead_sum, fill=(74, 74, 74))
        y += 20

    # ---- mosaic grid ---------------------------------------------------
    cols, rows = 5, 8
    gx, gy = 8, 221
    gap = 6
    tw = (W - 2 * gx - (cols - 1) * gap) // cols
    th = 86
    f_label = _font("bold", 10)
    f_head = _font("bold", 13)
    f_sum = _font("reg", 11)
    for i, (cont, head, summ) in enumerate(STORIES):
        r, c = divmod(i, cols)
        x = gx + c * (tw + gap)
        y = gy + r * (th + gap)
        colour = CONTINENT[cont]
        d.rounded_rectangle([x, y, x + tw, y + th], radius=5, fill=TILE_BG,
                            outline=(222, 224, 228), width=1)
        d.rectangle([x + 4, y + 4, x + tw - 4, y + 9], fill=colour)
        d.text((x + 7, y + 14), cont, font=f_label, fill=colour)
        d.text((x + tw - 7, y + 14), "%02d" % (i + 2), font=f_label,
               fill=GREY, anchor="ra")
        head_lines = _fit_lines(d, head, f_head, tw - 14, 2)
        hy = y + 30
        for line in head_lines:
            d.text((x + 7, hy), line, font=f_head, fill=INK)
            hy += 16
        sum_lines = _fit_lines(d, summ, f_sum, tw - 14, 2)
        sy = hy + 1
        for line in sum_lines:
            d.text((x + 7, sy), line, font=f_sum, fill=(74, 74, 74))
            sy += 13

    # ---- footer: legend + source line ----------------------------------
    fy = 958
    d.rectangle([0, fy, W, H], fill=NAVY)
    f_leg = _font("bold", 11)
    f_src = _font("reg", 11)
    items = list(CONTINENT.items())
    per_row = 4
    for k, (name, colour) in enumerate(items):
        r, c = divmod(k, per_row)
        x = 16 + c * 148
        y = fy + 10 + r * 20
        d.rectangle([x, y + 2, x + 12, y + 13], fill=colour)
        d.text((x + 18, y), name, font=f_leg, fill=WHITE)
    d.text((W - 16, fy + 12),
           "All 38 stories happened or were first reported on 27 November 2026.",
           font=f_src, fill=(200, 205, 215), anchor="ra")
    d.text((W - 16, fy + 30),
           "Sources: Reuters, NYT, BBC, WSJ, NPR, The Guardian.",
           font=f_src, fill=(200, 205, 215), anchor="ra")
    return img


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "out"
        os.makedirs(out_dir, exist_ok=True)
    img = draw_image()
    path = os.path.join(out_dir, "entry.png")
    img.save(path, format="PNG", optimize=True)
    print("wrote %s (%dx%d, %d bytes)"
          % (path, img.width, img.height, os.path.getsize(path)))


if __name__ == "__main__":
    main()
