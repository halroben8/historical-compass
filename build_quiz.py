#!/usr/bin/env python3
"""Build the Historical Compass quiz page from quiz_template.html.

Outputs:
  index.html                                  (repo version, portraits by relative path)
  ~/workspace/your_files/historical-compass-quiz.html
                                              (standalone: portraits embedded, opens anywhere)

Data comes from score_matrix.py (the verified scoring matrix).
"""
import base64, io, json, re, sys, unicodedata
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
from score_matrix import FIGURES  # noqa: E402
from PIL import Image  # noqa: E402

E, S, V, G, W = ("Economics", "Social & Rights", "Environment & Land",
                 "Government & Authority", "World & Nation")

QUESTIONS = [
    (E, "The government should guarantee basic necessities — food, housing, healthcare — for everyone, even if that means high taxes."),
    (E, "Private property and free markets create more prosperity than government planning does."),
    (E, "Large businesses and monopolies must be broken up or tightly controlled by the state."),
    (E, "Workers should have strong unions and a real say in how businesses are run."),
    (E, "Wealth should be redistributed so that no one becomes extremely rich while others live in poverty."),
    (E, "The government should own or control key industries such as railways, energy, and natural resources."),
    (S, "People should be free to say, publish, and believe what they want, even when it offends others or criticises the government."),
    (S, "All adults should have equal rights under the law regardless of race, sex, religion, or background."),
    (S, "Traditional customs and religious values should guide how society is run."),
    (S, "Harsh punishment is necessary to keep order and deter crime."),
    (S, "A person's private life and personal choices are their own business, not the state's or the church's."),
    (S, "Society works best when people respect established hierarchy and know their place in it."),
    (V, "Protecting land, forests, water, and wildlife matters even when it slows business or development."),
    (V, "The government should set aside large areas of land as protected parks and reserves."),
    (V, "Industrial growth and jobs are more important than environmental damage."),
    (V, "Local communities should control the land and resources around them, rather than distant companies or central governments."),
    (V, "Land and natural resources exist mainly to be used for human benefit and national strength."),
    (G, "In a crisis, a strong leader should be able to act without waiting for courts, legislatures, or voters."),
    (G, "Free elections and the rule of law matter more than getting results quickly."),
    (G, "Power should be spread among regions and local governments rather than concentrated in one central authority."),
    (G, "The state should be able to watch or restrict people it considers dangerous, even before they have committed a crime."),
    (G, "Ordinary people can be trusted to govern themselves through democracy."),
    (G, "A disciplined, unified state is stronger than one divided by parties, argument, and dissent."),
    (W, "My country should put its own interests first, even at the expense of other nations."),
    (W, "International cooperation and alliances make a country safer and stronger."),
    (W, "War is sometimes justified to defend or advance a nation's interests."),
    (W, "A country should avoid foreign wars and entanglements whenever possible."),
    (W, "Free trade between nations benefits everyone and should be encouraged."),
    (W, "Immigrants and newcomers strengthen a country and should be welcomed."),
    (W, "A powerful nation has the right to rule other peoples for their own good."),
]

IDEOLOGY = {
    "karl-marx": "Communism",
    "vladimir-lenin": "Marxism-Leninism",
    "joseph-stalin": "Communism (Stalinist)",
    "mao-zedong": "Maoism",
    "fidel-castro": "Revolutionary socialism",
    "hugo-chavez": "Bolivarian socialism",
    "adolf-hitler": "National Socialism",
    "benito-mussolini": "Fascism",
    "napoleon-bonaparte": "Bonapartism",
    "otto-von-bismarck": "Conservative statecraft",
    "mustafa-kemal-ataturk": "Kemalism (secular nationalism)",
    "lee-kuan-yew": "Authoritarian capitalism",
    "deng-xiaoping": "Socialism with Chinese characteristics",
    "clement-attlee": "Democratic socialism",
    "franklin-d-roosevelt": "New Deal liberalism",
    "indira-gandhi": "Indian democratic socialism",
    "nelson-mandela": "Democratic socialism",
    "pierre-trudeau": "Social liberalism",
    "abraham-lincoln": "Liberal nationalism",
    "theodore-roosevelt": "Progressive conservatism",
    "winston-churchill": "Conservative liberalism",
    "john-a-macdonald": "Tory conservatism",
    "margaret-thatcher": "Neoliberal conservatism",
    "ronald-reagan": "Reagan conservatism",
    "thomas-jefferson": "Classical liberalism",
    "mahatma-gandhi": "Gandhian decentralism",
    "martin-luther-king-jr": "Civil-rights liberalism",
}


def slug(name: str) -> str:
    s = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def data(img_for):
    figs = []
    for name, scores in FIGURES.items():
        sl = slug(name)
        assert len(scores) == 30, (name, len(scores))
        assert sl in IDEOLOGY, sl
        figs.append({"name": name, "ideology": IDEOLOGY[sl],
                     "scores": list(scores), "img": img_for(sl)})
    return {"questions": [{"cat": c, "text": t} for c, t in QUESTIONS],
            "figures": figs}


def main():
    template = (HERE / "quiz_template.html").read_text()

    repo = template.replace("/*__DATA__*/null",
                              json.dumps(data(lambda sl: f"assets/portraits/{sl}.webp")))
    (HERE / "index.html").write_text(repo)
    print("wrote index.html", len(repo), "bytes")

    def embedded(sl):
        p = HERE / "assets" / "portraits" / f"{sl}.webp"
        im = Image.open(p).convert("RGB")
        im.thumbnail((512, 512))
        buf = io.BytesIO()
        im.save(buf, "WEBP", quality=80)
        return "data:image/webp;base64," + base64.b64encode(buf.getvalue()).decode()

    solo = template.replace("/*__DATA__*/null", json.dumps(data(embedded)))
    out = Path.home() / "workspace" / "your_files" / "historical-compass-quiz.html"
    out.write_text(solo)
    print("wrote", out, len(solo), "bytes")


if __name__ == "__main__":
    main()
