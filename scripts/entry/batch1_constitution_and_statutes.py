"""Check-1 entry for the draft power map, Dec. 18, 2026.
Every evidence excerpt is checked word-for-word (after whitespace normalization) against the
locally saved source before the CSVs are written. Fragments are joined with ' … '.
Run with: python3 -I enter_batch1.py <project_dir> <text_dir>
"""
import csv, sys, re, hashlib, pathlib

PROJECT = pathlib.Path(sys.argv[1]); TEXT = pathlib.Path(sys.argv[2])
TODAY = "2026-12-18"
STAT = "https://statutes.capitol.texas.gov/Docs"
WB = "https://web.archive.org/web/{ts}/https://tcss.legis.texas.gov/resources"
STAMP = {"CN/htm/CN.3.htm":"20261218223919","CN/htm/CN.4.htm":"20261218223943","CN/htm/CN.5.htm":"20261218224007",
 "CN/htm/CN.7.htm":"20261218224032","CN/htm/CN.16.htm":"20261218224057","GV/htm/GV.322.htm":"20261218224122",
 "AG/htm/AG.11.htm":"20261218224147","NR/htm/NR.81.htm":"20261218224210","ED/htm/ED.7.htm":"20261218224236",
 "NR/htm/NR.31.htm":"20261218224334"}
def arch(path): return WB.format(ts=STAMP[path]) + "/" + path

SOURCES = {
  # source_id: (title, path under Docs/resources, publisher)
  "tx-const-art-3": ("Texas Constitution, Article 3: Legislative Department", "CN/htm/CN.3.htm"),
  "tx-const-art-4": ("Texas Constitution, Article 4: Executive Department", "CN/htm/CN.4.htm"),
  "tx-const-art-5": ("Texas Constitution, Article 5: Judicial Department", "CN/htm/CN.5.htm"),
  "tx-const-art-7": ("Texas Constitution, Article 7: Education", "CN/htm/CN.7.htm"),
  "tx-const-art-16": ("Texas Constitution, Article 16: General Provisions", "CN/htm/CN.16.htm"),
  "tx-gov-code-ch-322": ("Texas Government Code, Chapter 322: Legislative Budget Board", "GV/htm/GV.322.htm"),
  "tx-agric-code-ch-11": ("Texas Agriculture Code, Chapter 11: Administration", "AG/htm/AG.11.htm"),
  "tx-nat-res-code-ch-81": ("Texas Natural Resources Code, Chapter 81: Railroad Commission of Texas", "NR/htm/NR.81.htm"),
  "tx-nat-res-code-ch-31": ("Texas Natural Resources Code, Chapter 31: General Land Office", "NR/htm/NR.31.htm"),
  "tx-educ-code-ch-7": ("Texas Education Code, Chapter 7: State Organization", "ED/htm/ED.7.htm"),
}

def norm(s): return re.sub(r"\s+", " ", s).strip()
TEXTS = {sid: norm((TEXT / f"{sid}.txt").read_text()) for sid in SOURCES}

def deep(sid, anchor): return f"{STAT}/{SOURCES[sid][1]}#{anchor}"

problems = []
def check(rid, sid, evidence, *summaries):
    words = len(evidence.replace("…", " ").split())
    if words > 30: problems.append(f"{rid}: evidence is {words} words (max 30)")
    for frag in evidence.split(" … "):
        if norm(frag) not in TEXTS[sid]:
            problems.append(f"{rid}: excerpt not found in {sid}: {frag[:70]}")
    for s in summaries:
        if s and len(s.split()) > 30: problems.append(f"{rid}: one_sentence over 30 words")

VER = ["source_id","source_locator","deep_link","evidence","archive_url","source_id_2",
       "check1_by","check1_date","check2_date","check2_result","check2a_scripts","check2a_model",
       "check2a_verdict","check2a_reason","check2b_model","check2b_verdict","check2b_reason",
       "check3_by","check3_date","check3_result","status","last_verified",
       "source_last_auto_checked","high_stakes","notes"]

def ver(sid, locator, anchor, evidence, high, notes=""):
    n = notes
    if high: n = (n + " " if n else "") + "High-stakes: needs a second independent source (source_id_2) before check 2."
    return dict(source_id=sid, source_locator=locator, deep_link=deep(sid, anchor), evidence=evidence,
        archive_url=arch(SOURCES[sid][1]), source_id_2="", check1_by="claude-code", check1_date=TODAY,
        status="needs_verification", high_stakes=str(high).lower(), notes=n)

# ---------- entities ----------
E = []
def ent(eid, name, etype, branch, gov, one, sid, loc, anchor, ev, parent="", short="", acr="", order=0, notes=""):
    check(eid, sid, ev, one)
    E.append(dict(entity_id=eid, comptroller_agency_number="", name=name, short_name=short, acronym=acr,
        entity_type=etype, branch=branch, parent_entity_id=parent, governing_structure=gov,
        one_sentence=one, website="", explainer_path="", display_order=order,
        **ver(sid, loc, anchor, ev, False, notes)))

ent("texas-voters","Texas voters","other","executive","n/a",
    "Qualified voters elect the governor and the other officers of the executive department, except the secretary of state.",
    "tx-const-art-4","Art. 4, Sec. 2","4.2",
    "All the above officers of the Executive Department (except Secretary of State) shall be elected by the qualified voters of the State",
    short="Voters", order=1, notes="entity_type other: shown on the map as the starting point of elected offices; branch field is a placeholder (voters are not a branch).")
ent("governor","Governor of Texas","elected_office","executive","elected_single",
    "The governor is the chief executive officer of the State of Texas.",
    "tx-const-art-4","Art. 4, Sec. 1","4.1","a Governor, who shall be the Chief Executive Officer of the State", short="Governor", order=10)
ent("lieutenant-governor","Lieutenant Governor of Texas","elected_office","executive","elected_single",
    "The lieutenant governor is president of the Texas Senate and casts the deciding vote when the Senate is evenly divided.",
    "tx-const-art-4","Art. 4, Sec. 16(b)","4.16",
    "The Lieutenant Governor shall by virtue of his office be President of the Senate … when the Senate is equally divided to give the casting vote",
    short="Lieutenant governor", order=11, notes="Listed in the executive department (Art. 4, Sec. 1) but presides over the Senate.")
ent("attorney-general","Attorney General of Texas","elected_office","executive","elected_single",
    "The attorney general gives written legal advice to the governor and other executive officers when they request it.",
    "tx-const-art-4","Art. 4, Sec. 22","4.22",
    "give legal advice in writing to the Governor and other executive officers, when requested by them", short="Attorney general", acr="OAG", order=12)
ent("comptroller","Comptroller of Public Accounts","elected_office","executive","elected_single",
    "A bill that spends state money cannot be sent to the governor until the comptroller certifies the amount is within the funds estimated to be available.",
    "tx-const-art-3","Art. 3, Sec. 49a(b)","3.49a",
    "until and unless the Comptroller of Public Accounts endorses his certificate thereon showing that the amount appropriated is within the amount estimated to be available",
    short="Comptroller", order=13)
ent("land-commissioner","Commissioner of the General Land Office","elected_office","executive","elected_single",
    "The land commissioner directs the General Land Office's staff and carries out the legal duties tied to the state's public land.",
    "tx-nat-res-code-ch-31","Natural Resources Code Sec. 31.051","31.051",
    "superintend, control, and direct the official conduct of subordinate officers of the land office … relating to public real property of the state",
    short="Land commissioner", acr="GLO", order=14)
ent("agriculture-commissioner","Commissioner of Agriculture","elected_office","executive","elected_single",
    "The agriculture commissioner directs the Texas Department of Agriculture.",
    "tx-agric-code-ch-11","Agriculture Code Sec. 11.001","11.001",
    "The Department of Agriculture is under the direction of the commissioner of agriculture", short="Agriculture commissioner", order=15)
ent("railroad-commission","Railroad Commission of Texas","commission","executive","elected_board",
    "Among other things, the Railroad Commission has jurisdiction over oil and gas wells and common carrier pipelines in Texas.",
    "tx-nat-res-code-ch-81","Natural Resources Code Sec. 81.051(a)","81.051",
    "The commission has jurisdiction over all: (1) common carrier pipelines defined in Section 111.002 of this code in Texas; (2) oil and gas wells in Texas;",
    short="Railroad Commission", acr="RRC", order=16, notes="Despite its name, the commission's listed jurisdiction in Sec. 81.051 is pipelines, oil and gas wells, and hydrogen pipeline transportation and storage.")
ent("state-board-of-education","State Board of Education","board","executive","elected_board",
    "The State Board of Education has 15 members, each elected from a district.",
    "tx-educ-code-ch-7","Education Code Sec. 7.101(a)","7.101",
    "The State Board of Education is composed of 15 members elected from districts.", short="State Board of Education", acr="SBOE", order=17)
ent("secretary-of-state","Secretary of State","appointed_office","executive","appointed_single",
    "The secretary of state authenticates the publication of state laws and keeps a register of the governor's official acts.",
    "tx-const-art-4","Art. 4, Sec. 21","4.21",
    "He shall authenticate the publication of the laws, and keep a fair register of all official acts and proceedings of the Governor",
    short="Secretary of state", order=18)
ent("texas-legislature","Texas Legislature","chamber","legislative","n/a",
    "The Texas Legislature has two chambers: the Senate and the House of Representatives.",
    "tx-const-art-3","Art. 3, Sec. 1","3.1",
    "The Legislative power of this State shall be vested in a Senate and House of Representatives, which together shall be styled \"The Legislature of the State of Texas.\"",
    short="Legislature", order=20)
ent("texas-senate","Texas Senate","chamber","legislative","elected_board",
    "Half of the Senate's seats are filled at each election held every two years.",
    "tx-const-art-3","Art. 3, Sec. 3","3.3",
    "so that one half of the Senators shall be chosen biennially thereafter", parent="texas-legislature", short="Senate", order=21,
    notes="After each apportionment a new Senate is chosen and divided by lot into two classes (Art. 3, Sec. 3).")
ent("texas-house","Texas House of Representatives","chamber","legislative","elected_board",
    "Members of the Texas House are chosen by voters for two-year terms.",
    "tx-const-art-3","Art. 3, Sec. 4","3.4",
    "The Members of the House of Representatives shall be chosen by the qualified voters for the term of two years.",
    parent="texas-legislature", short="House", order=22)
ent("speaker-of-the-house","Speaker of the Texas House","elected_office","legislative","n/a",
    "The speaker is elected by the members of the Texas House from among themselves.",
    "tx-const-art-3","Art. 3, Sec. 9(b)","3.9",
    "proceed to the election of a Speaker from its own members", parent="texas-house", short="Speaker", order=23,
    notes="Elected by House members, not by voters. Powers that come from the House rules are not yet entered.")
ent("legislative-budget-board","Legislative Budget Board","legislative_agency","legislative","mixed",
    "The Legislative Budget Board is jointly chaired by the lieutenant governor and the speaker of the House.",
    "tx-gov-code-ch-322","Government Code Sec. 322.001(b)","322.001",
    "The lieutenant governor and the speaker are joint chairs of the board.", short="Legislative Budget Board", acr="LBB", order=24)
ent("supreme-court","Supreme Court of Texas","court","judicial","elected_board",
    "The Supreme Court's decisions are final, except in criminal law matters.",
    "tx-const-art-5","Art. 5, Sec. 3(a)","5.3",
    "Its jurisdiction shall be coextensive with the limits of the State and its determinations shall be final except in criminal law matters.",
    short="Supreme Court", order=30)
ent("court-of-criminal-appeals","Texas Court of Criminal Appeals","court","judicial","elected_board",
    "The Court of Criminal Appeals has final appellate jurisdiction in criminal cases across Texas, with exceptions set by the Constitution or by law.",
    "tx-const-art-5","Art. 5, Sec. 5(a)","5.5",
    "The Court of Criminal Appeals shall have final appellate jurisdiction coextensive with the limits of the state, and its determinations shall be final, in all criminal cases of whatever grade",
    short="Court of Criminal Appeals", order=31)

# ---------- relationships ----------
R = []
def rel(rid, f, t, rtype, sid, loc, anchor, ev, cond="", term="", count="", high=True, notes=""):
    check(rid, sid, ev)
    R.append(dict(relationship_id=rid, from_id=f, to_id=t, relationship_type=rtype, conditions=cond,
        term_length=term, count=count, **ver(sid, loc, anchor, ev, high, notes)))

ELECT_EXEC = "shall be elected by the qualified voters of the State"
rel("voters-elect-governor","texas-voters","governor","elects","tx-const-art-4","Art. 4, Sec. 4","4.4",
    "The Governor elected at the general election in 1974, and thereafter, … shall hold his office for the term of four years",
    term="4 years")
rel("voters-elect-lieutenant-governor","texas-voters","lieutenant-governor","elects","tx-const-art-4","Art. 4, Sec. 16(a)","4.16",
    "a Lieutenant Governor, who shall be chosen at every election for Governor by the same voters, in the same manner, continue in office for the same time",
    cond="Chosen separately from the governor at the same election", term="Same term as the governor")
for oid, name, extra in [("attorney-general","the Attorney General",""),("comptroller","The Comptroller of Public Accounts",""),
                         ("land-commissioner","the Commissioner of the General Land Office","")]:
    rel(f"voters-elect-{oid}","texas-voters",oid,"elects","tx-const-art-4","Art. 4, Secs. 2 and 23","4.23",
        f"{ELECT_EXEC} … {name}, … shall each hold office for the term of four years".replace(", …"," …"),
        term="4 years")
rel("voters-elect-agriculture-commissioner","texas-voters","agriculture-commissioner","elects","tx-agric-code-ch-11","Agriculture Code Sec. 11.004","11.004",
    "The commissioner is elected for a term of four years.", term="4 years", notes="The statute says the commissioner is elected; drawing the line from Texas voters is the map's modeling. Confirm in check 2 (Election Code may give a clearer source).")
rel("voters-elect-railroad-commission","texas-voters","railroad-commission","elects","tx-const-art-16","Art. 16, Sec. 30(b)","16.30",
    "composed of three Commissioners who shall be elected by the people at a general election for State officers, and their terms of office shall be six years",
    cond="One commissioner is elected every two years", term="6 years", count="3 commissioners")
rel("voters-elect-state-board-of-education","texas-voters","state-board-of-education","elects","tx-educ-code-ch-7","Education Code Sec. 7.101","7.101",
    "composed of 15 members elected from districts. (b) Members of the board are elected at biennial general elections",
    cond="Each member is elected from a district", count="15 members", notes="Term length not yet entered (set by Education Code; to fetch).")
rel("voters-elect-texas-senate","texas-voters","texas-senate","elects","tx-const-art-3","Art. 3, Secs. 2 and 3","3.2",
    "The Senate shall consist of thirty-one members. … The Senators shall be chosen by the qualified voters for the term of four years",
    cond="Half of the seats are filled every two years", term="4 years", count="31 members")
rel("voters-elect-texas-house","texas-voters","texas-house","elects","tx-const-art-3","Art. 3, Secs. 2 and 4","3.2",
    "The House of Representatives shall consist of 150 members. … The Members of the House of Representatives shall be chosen by the qualified voters for the term of two years.",
    term="2 years", count="150 members")
rel("house-elects-speaker","texas-house","speaker-of-the-house","elects","tx-const-art-3","Art. 3, Sec. 9(b)","3.9",
    "The House of Representatives shall, when it first assembles, organize temporarily, and thereupon proceed to the election of a Speaker from its own members.",
    cond="Elected when the House first assembles")
rel("voters-elect-supreme-court","texas-voters","supreme-court","elects","tx-const-art-5","Art. 5, Sec. 2","5.2",
    "Said Justices shall be elected (three of them each two years) by the qualified voters of the state at a general election; shall hold their offices six years",
    cond="Three justices are elected every two years", term="6 years")
rel("supreme-court-membership","supreme-court","supreme-court","member_of","tx-const-art-5","Art. 5, Sec. 2(a)","5.2",
    "The Supreme Court shall consist of the Chief Justice and eight Justices", count="Chief justice and 8 justices",
    notes="Self-referencing row used to carry the court's size.")
rel("voters-elect-court-of-criminal-appeals","texas-voters","court-of-criminal-appeals","elects","tx-const-art-5","Art. 5, Sec. 4(a)","5.4",
    "The Court of Criminal Appeals shall consist of eight Judges and one Presiding Judge. … shall hold their offices for a term of six years.",
    term="6 years", count="Presiding judge and 8 judges")
rel("governor-appoints-secretary-of-state","governor","secretary-of-state","appoints","tx-const-art-4","Art. 4, Sec. 21","4.21",
    "appointed by the Governor, by and with the advice and consent of the Senate, and who shall continue in office during the term of service of the Governor",
    cond="With the advice and consent of the Senate", term="Serves during the governor's term")
rel("governor-fills-vacancies","governor","governor","appoints","tx-const-art-4","Art. 4, Sec. 12(a)","4.12",
    "All vacancies in State or district offices, except members of the Legislature, shall be filled unless otherwise provided by law by appointment of the Governor.",
    cond="Unless the law provides otherwise. Does not include seats in the Legislature", notes="to_id is the governor because the target is 'state and district offices' in general.")
rel("senate-confirms-governor-appointments","texas-senate","governor","confirms","tx-const-art-4","Art. 4, Sec. 12(b)","4.12",
    "An appointment of the Governor made during a session of the Senate shall be with the advice and consent of two-thirds of the Senate present.",
    cond="Two-thirds of senators present, for appointments made during a Senate session",
    notes="Recess appointments: Art. 4, Sec. 12(c) also requires two-thirds of the Senate present. Not yet entered as its own row.")
rel("governor-fills-railroad-commission-vacancy","governor","railroad-commission","appoints","tx-const-art-16","Art. 16, Sec. 30(b)","16.30",
    "In case of vacancy in said office the Governor of the State shall fill said vacancy by appointment until the next general election.",
    cond="Only to fill a vacancy, until the next general election")
rel("governor-appoints-sboe-chair","governor","state-board-of-education","appoints","tx-educ-code-ch-7","Education Code Sec. 7.107(a)","7.107",
    "The governor, with the advice and consent of the senate, shall appoint the chair from among the membership of the board. The chair serves a term of two years.",
    cond="From among the elected members, with the advice and consent of the Senate", term="2 years", notes="This row is about the board's chair only; members are elected.")
rel("lieutenant-governor-presides-senate","lieutenant-governor","texas-senate","presides_over","tx-const-art-4","Art. 4, Sec. 16(b)","4.16",
    "The Lieutenant Governor shall by virtue of his office be President of the Senate")
rel("lieutenant-governor-co-chairs-lbb","lieutenant-governor","legislative-budget-board","co_chairs","tx-gov-code-ch-322","Government Code Sec. 322.001(b)","322.001",
    "The lieutenant governor and the speaker are joint chairs of the board.")
rel("speaker-co-chairs-lbb","speaker-of-the-house","legislative-budget-board","co_chairs","tx-gov-code-ch-322","Government Code Sec. 322.001(b)","322.001",
    "The lieutenant governor and the speaker are joint chairs of the board.")
rel("lieutenant-governor-appoints-lbb-senators","lieutenant-governor","legislative-budget-board","appoints","tx-gov-code-ch-322","Government Code Sec. 322.001(a)(6)","322.001",
    "three members of the senate appointed by the lieutenant governor", count="3 senators")
rel("speaker-appoints-lbb-members","speaker-of-the-house","legislative-budget-board","appoints","tx-gov-code-ch-322","Government Code Sec. 322.001(a)(7)","322.001",
    "two other members of the house appointed by the speaker", count="2 House members")
rel("legislature-includes-senate","texas-senate","texas-legislature","member_of","tx-const-art-3","Art. 3, Sec. 1","3.1",
    "vested in a Senate and House of Representatives", high=False)
rel("legislature-includes-house","texas-house","texas-legislature","member_of","tx-const-art-3","Art. 3, Sec. 1","3.1",
    "vested in a Senate and House of Representatives", high=False)

# ---------- powers ----------
P = []
def power(pid, oid, summary, basis, citation, sid, anchor, ev, changed_by="Constitutional amendment"):
    check(pid, sid, ev, summary)
    P.append(dict(power_id=pid, office_id=oid, power_summary=summary, legal_basis=basis, citation=citation,
        can_be_changed_by=changed_by, effective_date="", **ver(sid, citation, anchor, ev, True)))

power("governor-veto","governor","Can veto bills. To override, two-thirds of members present in the chamber where the bill started, then two-thirds of the other chamber's members, must vote for it.",
      "constitution","Tex. Const. art. 4, sec. 14","tx-const-art-4","4.14",
      "if he disapprove it, he shall return it, with his objections … two-thirds of the members present agree to pass the bill … approved by two-thirds of the members of that House")
power("governor-line-item-veto","governor","Can reject individual spending items in a bill while approving the rest of the bill.",
      "constitution","Tex. Const. art. 4, sec. 14","tx-const-art-4","4.14",
      "If any bill presented to the Governor contains several items of appropriation he may object to one or more of such items, and approve the other portion of the bill.")
power("governor-convene-legislature","governor","Can call the Legislature into session on extraordinary occasions, and must state the specific purpose.",
      "constitution","Tex. Const. art. 4, sec. 8(a)","tx-const-art-4","4.8",
      "The Governor may, on extraordinary occasions, convene the Legislature … His proclamation therefor shall state specifically the purpose for which the Legislature is convened.")
power("governor-commander-in-chief","governor","Is commander-in-chief of the state's military forces, except when they are called into service of the United States.",
      "constitution","Tex. Const. art. 4, sec. 7","tx-const-art-4","4.7",
      "He shall be Commander-in-Chief of the military forces of the State, except when they are called into actual service of the United States.")
power("lieutenant-governor-acting-governor","lieutenant-governor","Exercises the governor's powers while the governor is temporarily unable or temporarily disqualified to serve, has been impeached, or is absent from the state.",
      "constitution","Tex. Const. art. 4, sec. 16(c)","tx-const-art-4","4.16",
      "temporary inability or temporary disqualification of the Governor to serve, the impeachment of the Governor, or the absence of the Governor from the State … shall exercise the powers")
power("comptroller-revenue-estimate","comptroller","Before each regular session, gives the governor and the Legislature a sworn statement that includes an itemized estimate of expected revenue.",
      "constitution","Tex. Const. art. 3, sec. 49a(a)","tx-const-art-3","3.49a",
      "in advance of each Regular Session … to the Governor and to the Legislature upon its convening a statement under oath … an itemized estimate of the anticipated revenue")
power("attorney-general-represents-state","attorney-general","Represents the state in Texas Supreme Court cases in which the state is a party.",
      "constitution","Tex. Const. art. 4, sec. 22","tx-const-art-4","4.22",
      "The Attorney General shall represent the State in all suits and pleas in the Supreme Court of the State in which the State may be a party")
power("sboe-duties-limited","state-board-of-education","May perform only the duties about school districts and regional education service centers that the constitution or the Education Code assigns to it.",
      "statute","Tex. Educ. Code sec. 7.102(a)","tx-educ-code-ch-7","7.102",
      "The board may perform only those duties relating to school districts or regional education service centers assigned to the board by the constitution of this state",
      changed_by="Legislature (statute)")

if problems:
    print("PROBLEMS:"); print("\n".join(problems)); sys.exit(1)

def write(name, cols, rows):
    with open(PROJECT / "data" / name, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, extrasaction="raise"); w.writeheader()
        for r in rows: w.writerow({c: r.get(c, "") for c in cols})

write("entities.csv", ["entity_id","comptroller_agency_number","name","short_name","acronym","entity_type","branch",
      "parent_entity_id","governing_structure","one_sentence","website","explainer_path","display_order"] + VER, E)
write("relationships.csv", ["relationship_id","from_id","to_id","relationship_type","conditions","term_length","count"] + VER, R)
write("powers.csv", ["power_id","office_id","power_summary","legal_basis","citation","can_be_changed_by","effective_date"] + VER, P)

srows = []
for sid, (title, path) in SOURCES.items():
    local = PROJECT / "sources-archive" / f"{sid}.htm"
    srows.append(dict(source_id=sid, title=title, publisher="Texas Legislative Council (Texas Constitution and Statutes)",
        url=f"{STAT}/{path}", source_type="primary", document_date="", accessed_date=TODAY,
        archive_url=arch(path), local_copy_path=f"sources-archive/{sid}.htm",
        sha256=hashlib.sha256(local.read_bytes()).hexdigest(), content_fingerprint="", fingerprint_checked_date="",
        license_note="Public law text.",
        notes=f"Text fetched from https://tcss.legis.texas.gov/resources/{path} (the file the statutes site displays)."))
write("sources.csv", ["source_id","title","publisher","url","source_type","document_date","accessed_date","archive_url",
      "local_copy_path","sha256","content_fingerprint","fingerprint_checked_date","license_note","notes"], srows)
print(f"OK: {len(E)} entities, {len(R)} relationships, {len(P)} powers, {len(srows)} sources")
