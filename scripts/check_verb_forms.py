"""Findet Einträge, die laut Beschreibung Verbformen sind, es aber nicht sein können.

Bildet zu jedem Grundverb alle Formen (schwach und stark, mit den Verkürzungen aus
REGELN.md) und listet die Einträge ohne Wörterbuchquelle auf, die nicht dabei sind.
Absichtlich großzügig: Die Liste ist eine Vorauswahl zum Nachschlagen, kein Urteil.

    python3 -m scripts.check_verb_forms > verdacht.tsv
"""
import json
import re

# Infinitiv: Präsens 2./3. Sg. (Stamm), Präteritum, Konjunktiv II, Partizip II.
# "" = wie der Präsensstamm; mehrere Möglichkeiten durch "/".
STRONG = """
backen bäck buk büke gebacken
befehlen befiehl befahl befähle/beföhle befohlen
beginnen - begann begänne/begönne begonnen
beißen - biss bisse gebissen
bergen birg barg bärge geborgen
bersten birst barst bärste geborsten
biegen - bog böge gebogen
bieten beut bot böte geboten
binden - band bände gebunden
bitten - bat bäte gebeten
blasen bläs blies bliese geblasen
bleiben - blieb bliebe geblieben
bleichen - blich bliche geblichen
braten brät briet briete gebraten
brechen brich brach bräche gebrochen
brennen - brannte brennte gebrannt
bringen - brachte brächte gebracht
denken - dachte dächte gedacht
dingen - dang dänge gedungen
dreschen drisch drosch/drasch drösche/dräsche gedroschen
dringen - drang dränge gedrungen
dünken deuch deuchte deuchte gedeucht
empfehlen empfiehl empfahl empfähle/empföhle empfohlen
essen iss aß äße gegessen
fahren fähr fuhr führe gefahren
fallen fäll fiel fiele gefallen
fangen fäng fing finge gefangen
fechten ficht focht föchte gefochten
finden - fand fände gefunden
flechten flicht flocht flöchte geflochten
fliegen fleug flog flöge geflogen
fliehen fleuch floh flöhe geflohen
fließen fleuß floss flösse geflossen
fressen friss fraß fräße gefressen
frieren - fror fröre gefroren
gären - gor göre gegoren
gebären gebier gebar gebäre geboren
geben gib gab gäbe gegeben
gedeihen - gedieh gediehe gediehen
gehen - ging ginge gegangen
gelingen - gelang gelänge gelungen
gelten gilt galt gälte/gölte gegolten
genesen - genas genäse genesen
genießen - genoss genösse genossen
geschehen geschieh geschah geschähe geschehen
gewinnen - gewann gewänne/gewönne gewonnen
gießen geuß goss gösse gegossen
gleichen - glich gliche geglichen
gleiten - glitt glitte geglitten
glimmen - glomm glömme geglommen
graben gräb grub grübe gegraben
greifen - griff griffe gegriffen
halten hält hielt hielte gehalten
hängen - hing hinge gehangen
hangen häng hing hinge gehangen
hauen - hieb hiebe gehauen
heben - hob/hub höbe/hübe gehoben
heißen - hieß hieße geheißen
helfen hilf half hälfe/hülfe geholfen
kennen - kannte kennte gekannt
klimmen - klomm klömme geklommen
klingen - klang klänge geklungen
kneifen - kniff kniffe gekniffen
kommen kömm kam käme gekommen
kreischen - krisch krische gekrischen
kriechen kreuch kroch kröche gekrochen
küren - kor köre gekoren
laden läd lud lüde geladen
lassen läss ließ ließe gelassen
laufen läuf lief liefe gelaufen
leiden - litt litte gelitten
leihen - lieh liehe geliehen
lesen lies las läse gelesen
liegen - lag läge gelegen
löschen lisch losch lösche geloschen
lügen - log löge gelogen
mahlen - mahlte mahlte gemahlen
meiden - mied miede gemieden
melken milk molk mölke gemolken
messen miss maß mäße gemessen
misslingen - misslang misslänge misslungen
nehmen nimm nahm nähme genommen
nennen - nannte nennte genannt
pfeifen - pfiff pfiffe gepfiffen
pflegen - pflog pflöge gepflogen
preisen - pries priese gepriesen
quellen quill quoll quölle gequollen
raten rät riet riete geraten
reiben - rieb riebe gerieben
reißen - riss risse gerissen
reiten - ritt ritte geritten
rennen - rannte rennte gerannt
riechen reuch roch röche gerochen
ringen - rang ränge gerungen
rinnen - rann ränne/rönne geronnen
rufen - rief riefe gerufen
salzen - salzte salzte gesalzen
saufen säuf soff söffe gesoffen
saugen - sog söge gesogen
schaffen - schuf schüfe geschaffen
schallen - scholl schölle geschollen
scheiden - schied schiede geschieden
scheinen - schien schiene geschienen
scheißen - schiss schisse geschissen
schelten schilt schalt schölte/schälte gescholten
scheren schier schor schöre geschoren
schieben - schob schöbe geschoben
schießen - schoss schösse geschossen
schinden - schund schünde geschunden
schlafen schläf schlief schliefe geschlafen
schlagen schläg schlug schlüge geschlagen
schleichen - schlich schliche geschlichen
schleifen - schliff schliffe geschliffen
schleißen - schliss schlisse geschlissen
schließen schleuß schloss schlösse geschlossen
schlingen - schlang schlänge geschlungen
schmeißen - schmiss schmisse geschmissen
schmelzen schmilz schmolz schmölze geschmolzen
schnauben - schnob schnöbe geschnoben
schneiden - schnitt schnitte geschnitten
schrecken schrick schrak schräke geschrocken
schreiben - schrieb schriebe geschrieben
schreien - schrie schriee/schrie geschrien/geschrieen
schreiten - schritt schritte geschritten
schweigen - schwieg schwiege geschwiegen
schwellen schwill schwoll schwölle geschwollen
schwimmen - schwamm schwämme/schwömme geschwommen
schwinden - schwand schwände geschwunden
schwingen - schwang schwänge geschwungen
schwören - schwor/schwur schwüre/schwöre geschworen
sehen sieh sah sähe gesehen
senden - sandte sendete gesandt
sieden - sott sötte gesotten
singen - sang sänge gesungen
sinken - sank sänke gesunken
sinnen - sann sänne/sönne gesonnen
sitzen - saß säße gesessen
spalten - spaltete spaltete gespalten
speien - spie spiee/spie gespien/gespieen
spinnen - spann spänne/spönne gesponnen
spleißen - spliss splisse gesplissen
sprechen sprich sprach spräche gesprochen
sprießen - spross sprösse gesprossen
springen - sprang spränge gesprungen
stechen stich stach stäche gestochen
stecken - stak stäke gesteckt
stehen - stand/stund stände/stünde gestanden
stehlen stiehl stahl stähle/stöhle gestohlen
steigen - stieg stiege gestiegen
sterben stirb starb stürbe gestorben
stieben - stob stöbe gestoben
stinken - stank stänke gestunken
stoßen stöß stieß stieße gestoßen
streichen - strich striche gestrichen
streiten - stritt stritte gestritten
tragen träg trug trüge getragen
treffen triff traf träfe getroffen
treiben - trieb triebe getrieben
treten tritt trat träte getreten
triefen treuf troff tröffe getroffen
trinken - trank tränke/trünke getrunken
trügen - trog tröge getrogen
verderben verdirb verdarb verdürbe verdorben
verdrießen - verdross verdrösse verdrossen
vergessen vergiss vergaß vergäße vergessen
verlieren - verlor verlöre verloren
wachsen wächs wuchs wüchse gewachsen
wägen - wog wöge gewogen
wiegen - wog wöge gewogen
waschen wäsch wusch wüsche gewaschen
weben - wob wöbe gewoben
weichen - wich wiche gewichen
weisen - wies wiese gewiesen
wenden - wandte wendete gewandt
werben wirb warb würbe geworben
werfen wirf warf würfe/wärfe geworfen
winden - wand wände gewunden
winken - winkte winkte gewunken
wringen - wrang wränge gewrungen
wissen weiß wusste wüsste gewusst
zeihen - zieh ziehe geziehen
ziehen zeuch zog zöge gezogen
zwingen - zwang zwänge gezwungen
haben ha hatte hätte gehabt
tun tu tat täte getan
werden wird/wirst wurde/ward würde geworden
fragen fräg frug früge gefragt
stecken stick stak stäke gesteckt
bellen bill boll bölle gebollen
""".split("\n")

PREFIX = sorted("""ab an auf aus be bei bereit blank bloß da dabei dafür dagegen daher dahin dar daran darauf
davon dazu dazwischen durch ein einher empor ent entgegen entlang entzwei er fehl fern fertig fest fort frei gegen
ge gegenüber gleich groß gut her herab heran herauf heraus herbei herein herüber herum herunter hervor hin hinab
hinan hinauf hinaus hinein hintan hinter hinüber hinunter hinweg hinzu hoch inne klar klein krank kurz lahm lang leer
los miss mit nach nahe nieder ob quer ran rauf raus rein rüber rück rum runter rüber schief schwarz still statt tief
tot über überein um umher un unter ur ver voll vor voran voraus vorbei vorher vorüber vorweg wahr weg weh weis weiter
wider wieder wohl zer zu zurück zusammen zuvor zwischen miss brand teil heim preis acht haus maß bau ehe kund stand
ball kahl warm kalt heiß wett zurecht zugrunde irre übrig satt bruch not rad eis kopf seil lob schön schlank rück sonnen
tag nacht hand herz recht nass nasen fremd krumm offen stramm ur auseinander aneinander durcheinander notdurft dran
drauf drein drüber drunter rin blau scharf hohn aufrecht spitz blind wund lieb falsch fein schwer trocken bock
zwangs mund eil stopp prä re wach früh spät voll quer stock hoch kaputt""".split(), key=len, reverse=True)
INSEP = {"be", "ge", "ent", "er", "ver", "zer", "miss", "emp"}

ADJ = ["", "e", "em", "en", "er", "es"]


def personal(stem):
    """Präsens, Konjunktiv I und Imperativ zu einem Präsensstamm."""
    f = {stem, *(stem + e for e in ("e", "en", "est", "et", "st", "t", "n", "ens", "end"))}
    f |= {stem + "end" + a for a in ADJ}
    if stem[-1:] in "sßzx":
        f.add(stem + "t")
    return f


def past(form):
    f = {form}
    if form.endswith("te"):
        f |= {form + e for e in ("n", "st", "t")} | {form[:-1]}
    elif form.endswith("e"):  # Konjunktiv II
        s = form[:-1]
        f |= {s, s + "en", s + "est", s + "et", s + "st", s + "t", s + "n"}
    else:
        f |= {form + e for e in ("e", "en", "est", "et", "st", "t", "n", "ens")}
    return f


def participle(p):
    f = {p + a for a in ADJ}
    if p.endswith("en"):  # e-Tilgung: gebrochne, gesehn
        f |= {p[:-2] + "n" + a for a in ADJ}
    return f


def weak(inf):
    """(Formen, Partizipien ohne ge-) eines schwach gebeugten Verbs."""
    f = {inf, inf + "s", inf + "d"} | {inf + "d" + a for a in ADJ}
    if inf.endswith(("eln", "ern")):
        full = inf[:-1]
        short = full[:-2] + full[-1]
        f |= {full, full + "e", full + "st", full + "t", full + "n", short, short + "e", short + "en", short + "est", short + "et"}
        stems = [full]
    elif inf.endswith("en"):
        stem = inf[:-2]
        f |= personal(stem)
        stems = [stem]
        if stem.endswith(("d", "t", "m", "n", "chn", "ffn", "gn")):
            stems.append(stem + "e")
    else:  # tun, sein, freun
        stem = inf[:-1]
        f |= personal(stem) | {stem + "nd"}
        stems = [stem]
    parts = set()
    for s in stems:
        f |= past(s + "te")
        parts |= participle(s + "t")
    return f, parts


def strong_table():
    t = {}
    for line in STRONG:
        if line.strip():
            inf, pres, pret, konj, part = line.split()
            t.setdefault(inf, []).append((pres, pret, konj, part))
    return t


TABLE = strong_table()


def simple_forms(inf):
    f, parts = weak(inf)
    bare, geparts = set(parts), {"ge" + p for p in parts}
    for pres, pret, konj, part in TABLE.get(inf, []):
        for p in pres.split("/"):
            if p != "-":
                f |= {p, p + "e", p + "st", p + "t", p + "est", p + "et"}
        for p in pret.split("/") + konj.split("/"):
            f |= past(p)
        for p in part.split("/"):
            geparts |= participle(p)
            bare |= participle(p) | (participle(p[2:]) if p.startswith("ge") else set())
    return f, bare, geparts


def splits(inf, depth=2):
    yield "", inf
    if depth:
        for p in PREFIX:
            if inf.startswith(p) and len(inf) - len(p) >= 3:
                for q, rest in splits(inf[len(p):], depth - 1):
                    yield p + q, rest


def forms(inf):
    out = set()
    for pre, rest in splits(inf):
        f, bare, ge = simple_forms(rest)
        out |= {pre + x for x in f | bare | ge}
        out |= f | {pre + "zu" + rest} | {pre + "zu" + rest + "d" + a for a in ADJ}
    # Regelschreibung: kein ß nach kurzem Vokal, st+st fällt zusammen usw.
    out |= {re.sub(r"([sßxz])st$", r"\1t", x) for x in out}
    return out


IS_VERB_FORM = re.compile(
    r"\bVerb\b|\bImp(erativ|\.)|Präsens|Präs\.|Präteritum|Prät\.|Konj|\bPart(izip|\.)|\bPers(on (Sg|Pl|Sing|Plu)|\.)|Infinitiv|Gerundiv"
)


def suspects(entries):
    by_word = {d["word"]: d for d in entries}
    for d in entries:
        text, base = d.get("description") or "", d.get("base")
        if d.get("dict_source_count") or not base or d.get("source") == "community":
            continue
        if d.get("source") == "morphology" and d.get("dict_source_count") is None:
            continue  # nach Regel erzeugt
        if not IS_VERB_FORM.search(text):
            continue
        bases = {base} | set(re.findall(r"\bvon (?:sich )?([a-zäöüß]+n)\b", text))
        up = by_word.get(base, {}).get("base")
        if up:
            bases.add(up)
        bases = {b for b in bases if b.endswith("n")}
        known = set().union(*(forms(b) for b in bases)) if bases else set()
        # Schreibvarianten mit ss statt ß sind ein eigenes Thema.
        if d["word"] in known or d["word"] in {k.replace("ß", "ss") for k in known}:
            continue
        yield d


if __name__ == "__main__":
    with open("wordlist_accepted.jsonl", encoding="utf-8") as fh:
        entries = [json.loads(line) for line in fh if line.strip()]
    for d in suspects(entries):
        print(d["word"], d["base"], (d.get("description") or "-").replace("\n", " "), ",".join(d.get("corpus_sources") or []) or "-", sep="\t")
