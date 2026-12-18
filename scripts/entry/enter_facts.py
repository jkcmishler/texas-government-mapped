"""Check-1 entry for the draft power map, Dec. 18, 2026 (batch 1: constitution and statewide
offices; batch 2: state agencies; batch 3: more agencies, ERCOT, the Legislative Council and
the Office of Court Administration).
Every evidence excerpt is checked word-for-word (after whitespace normalization) against the
locally saved source before the CSVs are written. Fragments are joined with ' … '.
Run with: python3 scripts/entry/totext.py sources-archive <text_dir>
          python3 -I scripts/entry/enter_facts.py <project_dir> <text_dir>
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
BATCH2_STAMPS = {  # from the Wayback Machine's Save Page Now replies, Dec. 18, 2026
 "GV/htm/GV.523.htm":"20261218230451",
 "TN/htm/TN.201.htm":"20261218230516",
 "WA/htm/WA.5.htm":"20261218230540",
 "GV/htm/GV.411.htm":"20261218230604",
 "GV/htm/GV.492.htm":"20261218230628",
 "GV/htm/GV.493.htm":"20261218230653",
 "UT/htm/UT.12.htm":"20261218230717",
 "UT/htm/UT.32.htm":"20261218230742",
 "LA/htm/LA.301.htm":"20261218230807",
 "GV/htm/GV.571.htm":"20261218230830",
 "GV/htm/GV.325.htm":"20261218230855",
 "ED/htm/ED.61.htm":"20261218230919",
}
STAMP.update(BATCH2_STAMPS)
BATCH3_STAMPS = {  # from the Wayback Machine's Save Page Now replies, Dec. 18, 2026
 "UT/htm/UT.39.htm":"20261218233713",
 "HS/htm/HS.1001.htm":"20261218233737",
 "HR/htm/HR.40.htm":"20261218233801",
 "WA/htm/WA.6.htm":"20261218233826",
 "PW/htm/PW.11.htm":"20261218233850",
 "GV/htm/GV.323.htm":"20261218233914",
 "GV/htm/GV.72.htm":"20261218233939",
}
STAMP.update(BATCH3_STAMPS)
def arch(path): return WB.format(ts=STAMP[path]) + "/" + path if path in STAMP else "FAILED"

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
  # batch 2: state agencies
  "tx-gov-code-ch-523": ("Texas Government Code, Chapter 523: Health and Human Services Commission", "GV/htm/GV.523.htm"),
  "tx-transp-code-ch-201": ("Texas Transportation Code, Chapter 201: General Provisions and Administration", "TN/htm/TN.201.htm"),
  "tx-water-code-ch-5": ("Texas Water Code, Chapter 5: Texas Natural Resource Conservation Commission", "WA/htm/WA.5.htm"),
  "tx-gov-code-ch-411": ("Texas Government Code, Chapter 411: Department of Public Safety of the State of Texas", "GV/htm/GV.411.htm"),
  "tx-gov-code-ch-492": ("Texas Government Code, Chapter 492: Texas Board of Criminal Justice", "GV/htm/GV.492.htm"),
  "tx-gov-code-ch-493": ("Texas Government Code, Chapter 493: Texas Department of Criminal Justice", "GV/htm/GV.493.htm"),
  "tx-util-code-ch-12": ("Texas Utilities Code, Chapter 12: Organization of Commission", "UT/htm/UT.12.htm"),
  "tx-util-code-ch-32": ("Texas Utilities Code, Chapter 32: Jurisdiction and Powers of Commission", "UT/htm/UT.32.htm"),
  "tx-labor-code-ch-301": ("Texas Labor Code, Chapter 301: Texas Workforce Commission", "LA/htm/LA.301.htm"),
  "tx-gov-code-ch-571": ("Texas Government Code, Chapter 571: Texas Ethics Commission", "GV/htm/GV.571.htm"),
  "tx-gov-code-ch-325": ("Texas Government Code, Chapter 325: Sunset Law (Texas Sunset Act)", "GV/htm/GV.325.htm"),
  "tx-educ-code-ch-61": ("Texas Education Code, Chapter 61: Texas Higher Education Coordinating Board", "ED/htm/ED.61.htm"),
  # batch 3
  "tx-util-code-ch-39": ("Texas Utilities Code, Chapter 39: Restructuring of Electric Utility Industry", "UT/htm/UT.39.htm"),
  "tx-health-safety-code-ch-1001": ("Texas Health and Safety Code, Chapter 1001: Department of State Health Services", "HS/htm/HS.1001.htm"),
  "tx-hum-res-code-ch-40": ("Texas Human Resources Code, Chapter 40: Department of Family and Protective Services", "HR/htm/HR.40.htm"),
  "tx-water-code-ch-6": ("Texas Water Code, Chapter 6: Texas Water Development Board", "WA/htm/WA.6.htm"),
  "tx-parks-wildlife-code-ch-11": ("Texas Parks and Wildlife Code, Chapter 11: Parks and Wildlife Department", "PW/htm/PW.11.htm"),
  "tx-gov-code-ch-323": ("Texas Government Code, Chapter 323: Texas Legislative Council", "GV/htm/GV.323.htm"),
  "tx-gov-code-ch-72": ("Texas Government Code, Chapter 72: Office of Court Administration", "GV/htm/GV.72.htm"),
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

def versions(sid, anchor):
    return len(re.findall(r"Sec\. " + re.escape(anchor) + r"\. ", TEXTS[sid]))

def ver(sid, locator, anchor, evidence, high, notes=""):
    n = notes
    if "." in anchor and versions(sid, anchor) > 1:
        n = (n + " " if n else "") + f"The source has {versions(sid, anchor)} versions of Sec. {anchor}; confirm which one the evidence comes from and that it is in effect."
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

# =====================================================================
# BATCH 2: STATE AGENCIES (entered Dec. 18, 2026)
# Each agency: what it is or does, who appoints its leaders, the chair if the governor picks
# one, and its Sunset date (the date it is abolished unless the Legislature continues it).
# =====================================================================
UNLESS = "Unless continued in existence as provided by that chapter"
def sunset(eid, sid, loc, anchor, ev, cond):
    rel(f"sunset-reviews-{eid}", "sunset-advisory-commission", eid, "reviews_sunset", sid, loc, anchor, ev, cond=cond)

ent("health-and-human-services-commission","Texas Health and Human Services Commission","agency","executive","appointed_single",
    "HHSC is the state agency with primary responsibility for making sure state health and human services are delivered.",
    "tx-gov-code-ch-523","Government Code Sec. 523.0001(b)","523.0001",
    "The commission is the state agency with primary responsibility for ensuring the delivery of state health and human services",
    short="Health and Human Services Commission", acr="HHSC", order=40)
rel("governor-appoints-hhsc-executive-commissioner","governor","health-and-human-services-commission","appoints","tx-gov-code-ch-523",
    "Government Code Secs. 523.0051 and 523.0053","523.0051",
    "governed by an executive commissioner … The governor appoints the executive commissioner with the advice and consent of the senate … serves a two-year term expiring February 1 of each odd-numbered year",
    count="the executive commissioner, who governs the commission", cond="With the advice and consent of the Senate",
    term="2 years, ending February 1 of each odd-numbered year")
sunset("health-and-human-services-commission","tx-gov-code-ch-523","Government Code Sec. 523.0003","523.0003",
    UNLESS + ", the commission is abolished September 1, 2027",
    "Unless continued under the Texas Sunset Act, abolished September 1, 2027")

ent("texas-education-agency","Texas Education Agency","agency","executive","appointed_single",
    "The Texas Education Agency is made up of the commissioner of education and the agency staff.",
    "tx-educ-code-ch-7","Education Code Sec. 7.002(a)","7.002",
    "The commissioner of education and the agency staff comprise the Texas Education Agency.",
    short="Texas Education Agency", acr="TEA", order=41)
rel("governor-appoints-commissioner-of-education","governor","texas-education-agency","appoints","tx-educ-code-ch-7",
    "Education Code Secs. 7.051 and 7.052","7.051",
    "The governor, with the advice and consent of the senate, shall appoint the commissioner of education. … four years commensurate with the term of the governor",
    count="the commissioner of education", cond="With the advice and consent of the Senate",
    term="4 years, matching the governor's term")
sunset("texas-education-agency","tx-educ-code-ch-7","Education Code Sec. 7.004(a)","7.004",
    UNLESS + ", the agency is abolished September 1, 2029.",
    "Unless continued under the Texas Sunset Act, abolished September 1, 2029")

ent("texas-department-of-transportation","Texas Department of Transportation","agency","executive","appointed_board",
    "The Texas Transportation Commission governs the Texas Department of Transportation.",
    "tx-transp-code-ch-201","Transportation Code Sec. 201.201","201.201",
    "The commission governs the Texas Department of Transportation.",
    short="Department of Transportation", acr="TxDOT", order=42,
    notes="'Commission' means the Texas Transportation Commission (Transportation Code Sec. 201.001).")
rel("governor-appoints-transportation-commission","governor","texas-department-of-transportation","appoints","tx-transp-code-ch-201",
    "Transportation Code Secs. 201.051(a) and 201.052","201.051",
    "The Texas Transportation Commission consists of five members appointed by the governor with the advice and consent of the senate. … Members of the commission serve staggered six-year terms",
    count="the 5 members of the Texas Transportation Commission", cond="With the advice and consent of the Senate",
    term="6 years, staggered")
rel("governor-designates-transportation-commission-chair","governor","texas-department-of-transportation","appoints","tx-transp-code-ch-201",
    "Transportation Code Sec. 201.053(a)","201.053",
    "The governor shall designate one commissioner as the chair of the commission, who shall serve as presiding officer of the commission.",
    cond="From among the commissioners")
sunset("texas-department-of-transportation","tx-transp-code-ch-201","Transportation Code Sec. 201.204","201.204",
    UNLESS + ", the department is abolished September 1, 2029.",
    "Unless continued under the Texas Sunset Act, abolished September 1, 2029")

ent("texas-commission-on-environmental-quality","Texas Commission on Environmental Quality","commission","executive","appointed_board",
    "TCEQ has primary responsibility for carrying out the state constitution and laws on conserving natural resources and protecting the environment.",
    "tx-water-code-ch-5","Water Code Sec. 5.012","5.012",
    "The commission is the agency of the state given primary responsibility for implementing the constitution and laws of this state relating to the conservation of natural resources",
    short="Commission on Environmental Quality", acr="TCEQ", order=43,
    notes="Evidence stops at 30 words; the full sentence continues 'and the protection of the environment.'")
rel("governor-appoints-tceq-commissioners","governor","texas-commission-on-environmental-quality","appoints","tx-water-code-ch-5",
    "Water Code Secs. 5.052(a) and 5.056(a)","5.052",
    "composed of three members who are appointed by the governor with the advice and consent of the senate to represent the general public … staggered terms of six years",
    count="the 3 commissioners", cond="With the advice and consent of the Senate. They represent the general public",
    term="6 years, staggered")
rel("governor-designates-tceq-chair","governor","texas-commission-on-environmental-quality","appoints","tx-water-code-ch-5",
    "Water Code Sec. 5.058(a)","5.058",
    "The governor shall designate a member of the commission as the presiding officer of the commission to serve in that capacity at the pleasure of the governor.",
    cond="From among the commissioners. Serves as presiding officer at the governor's pleasure")
sunset("texas-commission-on-environmental-quality","tx-water-code-ch-5","Water Code Sec. 5.014","5.014",
    UNLESS + ", the commission is abolished September 1, 2035.",
    "Unless continued under the Texas Sunset Act, abolished September 1, 2035")

ent("department-of-public-safety","Texas Department of Public Safety","agency","executive","appointed_board",
    "DPS is the state agency that enforces the laws protecting public safety and works to prevent and detect crime.",
    "tx-gov-code-ch-411","Government Code Sec. 411.002(a)","411.002",
    "is an agency of the state to enforce the laws protecting the public safety and provide for the prevention and detection of crime",
    short="Department of Public Safety", acr="DPS", order=44)
rel("governor-appoints-public-safety-commission","governor","department-of-public-safety","appoints","tx-gov-code-ch-411",
    "Government Code Sec. 411.003(a)-(c)","411.003",
    "The Public Safety Commission controls the department. … composed of five citizens of this state appointed by the governor with the advice and consent of the senate … staggered six-year terms",
    count="the 5 members of the Public Safety Commission, which controls the department", cond="With the advice and consent of the Senate",
    term="6 years, staggered")
rel("governor-designates-public-safety-commission-chair","governor","department-of-public-safety","appoints","tx-gov-code-ch-411",
    "Government Code Sec. 411.003(d)","411.003",
    "The governor shall designate one member of the commission as chairman of the commission to serve in that capacity at the pleasure of the governor.",
    cond="From among the commissioners. Serves at the governor's pleasure")
sunset("department-of-public-safety","tx-gov-code-ch-411","Government Code Sec. 411.002(c)","411.002",
    UNLESS + ", the department is abolished and Subsections (a) and (b) expire September 1, 2031.",
    "Unless continued under the Texas Sunset Act, abolished September 1, 2031")

ent("texas-department-of-criminal-justice","Texas Department of Criminal Justice","agency","executive","appointed_board",
    "TDCJ's mission is to provide public safety, promote positive change in offender behavior, reintegrate offenders into society and assist crime victims.",
    "tx-gov-code-ch-493","Government Code Sec. 493.001","493.001",
    "The mission of the department is to provide public safety, promote positive change in offender behavior, reintegrate offenders into society, and assist victims of crime.",
    short="Department of Criminal Justice", acr="TDCJ", order=45)
rel("governor-appoints-board-of-criminal-justice","governor","texas-department-of-criminal-justice","appoints","tx-gov-code-ch-492",
    "Government Code Secs. 492.001 and 492.002","492.002",
    "The board governs the department. … The board is composed of nine members appointed by the governor with the advice and consent of the senate. … Members serve staggered six-year terms",
    count="the 9 members of the Texas Board of Criminal Justice, which governs the department", cond="With the advice and consent of the Senate",
    term="6 years, staggered", notes="'Board' means the Texas Board of Criminal Justice (Government Code Sec. 491.001).")
sunset("texas-department-of-criminal-justice","tx-gov-code-ch-492","Government Code Sec. 492.012","492.012",
    "The Texas Board of Criminal Justice and the Texas Department of Criminal Justice are subject to Chapter 325 … the board and the department are abolished September 1, 2037.",
    "Unless continued under the Texas Sunset Act, the department and its board are abolished September 1, 2037")

ent("public-utility-commission","Public Utility Commission of Texas","commission","executive","appointed_board",
    "With some exceptions, the PUC has exclusive original jurisdiction over electric utilities' rates, operations and services outside cities, and inside cities that give it that jurisdiction.",
    "tx-util-code-ch-32","Utilities Code Sec. 32.001(a)","32.001",
    "Except as provided by Section 32.002, the commission has exclusive original jurisdiction over the rates, operations, and services of an electric utility in: … areas outside a municipality … surrenders its jurisdiction",
    short="Public Utility Commission", acr="PUC", order=46,
    notes="Cities that keep jurisdiction regulate utilities inside their limits; the PUC hears appeals of those orders (Sec. 32.001(b)). ERCOT is not entered yet.")
rel("governor-appoints-puc-commissioners","governor","public-utility-commission","appoints","tx-util-code-ch-12",
    "Utilities Code Sec. 12.051(a) and (c)","12.051",
    "The commission is composed of five commissioners appointed by the governor with the advice and consent of the senate. … Commissioners serve staggered, six-year terms.",
    count="the 5 commissioners", cond="With the advice and consent of the Senate", term="6 years, staggered")
rel("governor-designates-puc-chair","governor","public-utility-commission","appoints","tx-util-code-ch-12",
    "Utilities Code Sec. 12.052(a)","12.052",
    "The governor shall designate a commissioner as the presiding officer.", cond="From among the commissioners")
sunset("public-utility-commission","tx-util-code-ch-12","Utilities Code Sec. 12.005","12.005",
    "Unless continued in existence as provided by that chapter or by Chapter 39, the commission is abolished September 1, 2029.",
    "Unless continued under the Texas Sunset Act or Utilities Code Chapter 39, abolished September 1, 2029")

ent("texas-workforce-commission","Texas Workforce Commission","commission","executive","appointed_board",
    "TWC runs the state's integrated workforce development system and administers its unemployment compensation insurance program.",
    "tx-labor-code-ch-301","Labor Code Sec. 301.001(a)","301.001",
    "established to operate an integrated workforce development system in this state … to administer the unemployment compensation insurance program in this state",
    short="Workforce Commission", acr="TWC", order=47)
rel("governor-appoints-twc-commissioners","governor","texas-workforce-commission","appoints","tx-labor-code-ch-301",
    "Labor Code Secs. 301.002 and 301.005(a)","301.002",
    "composed of three members … a representative of labor … a representative of employers … a representative of the public … The governor shall appoint the members … staggered six-year terms",
    count="the 3 commissioners (one representing labor, one representing employers and one representing the public)",
    term="6 years, staggered",
    notes="Sec. 301.002 as fetched does not mention Senate confirmation; none is stated here. Check whether another provision requires it.")
rel("governor-designates-twc-chair","governor","texas-workforce-commission","appoints","tx-labor-code-ch-301",
    "Labor Code Sec. 301.006(a)","301.006",
    "The governor shall designate the chair of the commission from among the members of the commission. … at the pleasure of the governor for a two-year term",
    cond="From among the commissioners. Serves at the governor's pleasure", term="2 years")
sunset("texas-workforce-commission","tx-labor-code-ch-301","Labor Code Sec. 301.008","301.008",
    UNLESS + ", the commission is abolished September 1, 2027.",
    "Unless continued under the Texas Sunset Act, abolished September 1, 2027")

ent("higher-education-coordinating-board","Texas Higher Education Coordinating Board","board","executive","appointed_board",
    "The Coordinating Board performs only the functions listed in its chapter of the Education Code and those the Legislature assigns to it.",
    "tx-educ-code-ch-61","Education Code Sec. 61.021(a)","61.021",
    "It shall perform only the functions which are enumerated in this chapter and which the legislature may assign to it.",
    short="Higher Education Coordinating Board", acr="THECB", order=48)
rel("governor-appoints-thecb-members","governor","higher-education-coordinating-board","appoints","tx-educ-code-ch-61",
    "Education Code Sec. 61.022(a)","61.022",
    "nine members appointed by the governor so as to provide representation from all areas of the state with the advice and consent of the senate … staggered six-year terms",
    count="the 9 members", cond="With the advice and consent of the Senate. Members represent all areas of the state",
    term="6 years, staggered")
rel("governor-designates-thecb-chair","governor","higher-education-coordinating-board","appoints","tx-educ-code-ch-61",
    "Education Code Sec. 61.023","61.023",
    "The governor shall designate a chairman and vice chairman of the board.", cond="The governor also designates the vice chair")
sunset("higher-education-coordinating-board","tx-educ-code-ch-61","Education Code Sec. 61.0211","61.0211",
    UNLESS + ", the board is abolished and this chapter expires September 1, 2029.",
    "Unless continued under the Texas Sunset Act, abolished September 1, 2029")

ent("texas-ethics-commission","Texas Ethics Commission","commission","legislative","appointed_board",
    "The Ethics Commission may recommend legislators' salaries, and it sets the per diem for legislators and the lieutenant governor.",
    "tx-const-art-3","Art. 3, Sec. 24a(e)","3.24a",
    "The commission may recommend the salary of the members of the legislature … The commission shall set the per diem of members of the legislature and the lieutenant governor",
    short="Ethics Commission", acr="TEC", order=50,
    notes="Created in Article 3 (Legislative Department) of the Texas Constitution; the branch field follows that placement. Its other duties are set by law (Art. 3, Sec. 24a(d); Government Code ch. 571).")
rel("ethics-commission-membership","texas-ethics-commission","texas-ethics-commission","member_of","tx-const-art-3",
    "Art. 3, Sec. 24a(a) and (c)","3.24a",
    "The Texas Ethics Commission is a state agency consisting of the following eight members … commission members serve for four-year terms",
    count="8 members", term="4 years", notes="Self-referencing row used to carry the commission's size and term.")
for rid, who, listfrom, ev in [
    ("governor-appoints-tec-from-house-list","governor","House members",
     "two members of different political parties appointed by the governor from a list of at least 10 names submitted by the members of the house of representatives"),
    ("governor-appoints-tec-from-senate-list","governor","senators",
     "two members of different political parties appointed by the governor from a list of at least 10 names submitted by the members of the senate"),
    ("speaker-appoints-tec-members","speaker-of-the-house","House members",
     "two members of different political parties appointed by the speaker of the house of representatives from a list of at least 10 names submitted by the members of the house"),
    ("lieutenant-governor-appoints-tec-members","lieutenant-governor","senators",
     "two members of different political parties appointed by the lieutenant governor from a list of at least 10 names submitted by the members of the senate")]:
    rel(rid, who, "texas-ethics-commission", "appoints", "tx-const-art-3", "Art. 3, Sec. 24a(a)", "3.24a", ev,
        count="2 members", cond=f"Of different political parties, from a list of at least 10 names submitted by {listfrom}",
        notes="Full text: each list comes from the members of that chamber from each political party required by law to hold a primary.")
sunset("texas-ethics-commission","tx-gov-code-ch-571","Government Code Sec. 571.022","571.022",
    "The commission is subject to review under Chapter 325 (Texas Sunset Act), but is not abolished under that chapter.",
    "Reviewed under the Texas Sunset Act, but not abolished under it")

ent("sunset-advisory-commission","Sunset Advisory Commission","legislative_agency","legislative","appointed_board",
    "The Sunset Advisory Commission reviews each state agency subject to the Texas Sunset Act and prepares a written report on it.",
    "tx-gov-code-ch-325","Government Code Sec. 325.008(a)(3)","325.008",
    "conduct a review of the agency based on the criteria provided in Section 325.011 and prepare a written report",
    short="Sunset Advisory Commission", order=25,
    notes="The review happens before January 1 of the year the agency is abolished or reviewed (Sec. 325.008(a)).")
rel("lieutenant-governor-appoints-sunset-members","lieutenant-governor","sunset-advisory-commission","appoints","tx-gov-code-ch-325",
    "Government Code Sec. 325.003(a)","325.003",
    "consists of five members of the senate and one public member appointed by the lieutenant governor",
    count="5 senators and 1 public member")
rel("speaker-appoints-sunset-members","speaker-of-the-house","sunset-advisory-commission","appoints","tx-gov-code-ch-325",
    "Government Code Sec. 325.003(a)","325.003",
    "five members of the house of representatives and one public member appointed by the speaker of the house",
    count="5 House members and 1 public member")
power("legislature-continues-sunset-agency","texas-legislature",
      "In the regular session just before a Sunset Act agency would be abolished, the Legislature may pass a law continuing it for up to 12 years.",
      "statute","Tex. Gov't Code sec. 325.015(a)","tx-gov-code-ch-325","325.015",
      "During the regular session immediately before the abolition of a state agency … the legislature by law may continue the agency … for a period not to exceed 12 years",
      changed_by="Legislature (statute)")
power("txdot-highway-system","texas-department-of-transportation",
      "Its commission plans and makes policies for the location, construction and maintenance of a comprehensive system of state highways and public roads.",
      "statute","Tex. Transp. Code sec. 201.103(a)","tx-transp-code-ch-201","201.103",
      "The commission shall plan and make policies for the location, construction, and maintenance of a comprehensive system of state highways and public roads.",
      changed_by="Legislature (statute)")


# =====================================================================
# BATCH 3 (entered Dec. 18, 2026)
# =====================================================================
NOT_ABOLISHED = "but is not abolished under that chapter"

ent("department-of-state-health-services","Texas Department of State Health Services","agency","executive","appointed_single",
    "DSHS performs only functions related to public health, including collecting health care data and maintaining the Texas Health Care Information Collection program.",
    "tx-health-safety-code-ch-1001","Health and Safety Code Sec. 1001.002(c)","1001.002",
    "the department performs only functions related to public health, including health care data collection and maintenance of the Texas Health Care Information Collection program",
    short="Department of State Health Services", acr="DSHS", order=40.1)
rel("hhsc-appoints-dshs-commissioner","health-and-human-services-commission","department-of-state-health-services","appoints","tx-health-safety-code-ch-1001",
    "Health and Safety Code Sec. 1001.051(a)","1001.051",
    "The executive commissioner shall appoint a commissioner of the department with the approval of the governor.",
    count="the department's commissioner", cond="The appointment is made by HHSC's executive commissioner, with the approval of the governor",
    notes="Government Code Sec. 524.0051 says the same for each health and human services agency (DSHS is one, Sec. 521.0001(5)) and adds that the agency commissioner serves at the executive commissioner's pleasure.")
sunset("department-of-state-health-services","tx-health-safety-code-ch-1001","Health and Safety Code Sec. 1001.003","1001.003",
    UNLESS + ", the department is abolished and this chapter expires September 1, 2027.",
    "Unless continued under the Texas Sunset Act, abolished September 1, 2027")

ent("department-of-family-and-protective-services","Texas Department of Family and Protective Services","agency","executive","appointed_single",
    "DFPS performs only functions related to child protective services, adult protective services (with some exceptions) and family support services.",
    "tx-hum-res-code-ch-40","Human Resources Code Sec. 40.0025(b)","40.0025",
    "the department performs only functions … related to the following services: (1) child protective services … (2) adult protective services, other than investigations … (3) family support services functions",
    short="Department of Family and Protective Services", acr="DFPS", order=40.2)
rel("governor-appoints-dfps-commissioner","governor","department-of-family-and-protective-services","appoints","tx-hum-res-code-ch-40",
    "Human Resources Code Sec. 40.027(a)-(b)","40.027",
    "The governor, with the advice and consent of the senate, shall appoint a commissioner. … The commissioner serves a term of two years.",
    count="the commissioner", cond="With the advice and consent of the Senate", term="2 years",
    notes="Checked against Government Code Sec. 524.0051 (HHSC's executive commissioner appoints the commissioner of each 'health and human services agency'): Sec. 521.0001(5) lists DSHS, not DFPS, as such an agency. Confirm in check 2.")
sunset("department-of-family-and-protective-services","tx-hum-res-code-ch-40","Human Resources Code Sec. 40.003","40.003",
    UNLESS + ", the department is abolished and this chapter expires September 1, 2027.",
    "Unless continued under the Texas Sunset Act, abolished September 1, 2027")

ent("texas-water-development-board","Texas Water Development Board","board","executive","appointed_board",
    "The Water Development Board is the state agency primarily responsible for water planning and for administering water financing for the state.",
    "tx-water-code-ch-6","Water Code Sec. 6.011","6.011",
    "The board is the state agency primarily responsible for water planning and for administering water financing for the state.",
    short="Water Development Board", acr="TWDB", order=43.1)
rel("governor-appoints-twdb-members","governor","texas-water-development-board","appoints","tx-water-code-ch-6",
    "Water Code Secs. 6.052(a) and 6.056(a)","6.052",
    "composed of three members who are appointed by the governor with the advice and consent of the senate … staggered terms of six years",
    count="the 3 members", cond="With the advice and consent of the Senate", term="6 years, staggered",
    notes="Sec. 6.052(a) also requires one member each with experience in engineering, finance, and law or business.")
rel("governor-designates-twdb-chair","governor","texas-water-development-board","appoints","tx-water-code-ch-6",
    "Water Code Sec. 6.059","6.059",
    "The governor shall designate one member as chairman of the board to serve at the will of the governor.",
    cond="From among the members. Serves at the governor's will")
sunset("texas-water-development-board","tx-water-code-ch-6","Water Code Sec. 6.013","6.013",
    "is subject to review under Chapter 325, Government Code (Texas Sunset Act), " + NOT_ABOLISHED + ". … reviewed during the period in which state agencies abolished in 2035",
    "Reviewed under the Texas Sunset Act with the agencies due in 2035, but not abolished under it")

ent("texas-parks-and-wildlife-department","Texas Parks and Wildlife Department","agency","executive","appointed_board",
    "The Parks and Wildlife Department is a state agency under the policy direction of the Parks and Wildlife Commission.",
    "tx-parks-wildlife-code-ch-11","Parks and Wildlife Code Sec. 11.011","11.011",
    "The Parks and Wildlife Department is established as an agency of the state. It is under the policy direction of the Parks and Wildlife Commission.",
    short="Parks and Wildlife Department", acr="TPWD", order=43.2)
rel("governor-appoints-parks-and-wildlife-commission","governor","texas-parks-and-wildlife-department","appoints","tx-parks-wildlife-code-ch-11",
    "Parks and Wildlife Code Secs. 11.012(a) and 11.013","11.012",
    "consists of nine members appointed by the governor with the advice and consent of two-thirds of the members of the senate present and voting. … staggered terms of six years",
    count="the 9 members of the Parks and Wildlife Commission", cond="With the advice and consent of two-thirds of senators present and voting",
    term="6 years, staggered")
rel("governor-designates-parks-and-wildlife-chair","governor","texas-parks-and-wildlife-department","appoints","tx-parks-wildlife-code-ch-11",
    "Parks and Wildlife Code Sec. 11.014(a)","11.014",
    "The governor shall designate a member of the commission as the presiding officer of the commission to serve in that capacity at the pleasure of the governor.",
    cond="From among the commissioners. Serves as presiding officer at the governor's pleasure")
sunset("texas-parks-and-wildlife-department","tx-parks-wildlife-code-ch-11","Parks and Wildlife Code Sec. 11.0111","11.0111",
    UNLESS + ", the department is abolished September 1, 2035.",
    "Unless continued under the Texas Sunset Act, abolished September 1, 2035")

ent("ercot-independent-organization","Independent organization for the ERCOT power region","other","executive","mixed",
    "The organization certified for the ERCOT power region must ensure the regional electrical network's reliability and adequacy and nondiscriminatory access to transmission and distribution systems, among other duties.",
    "tx-util-code-ch-39","Utilities Code Sec. 39.151(a)","39.151",
    "ensure access to the transmission and distribution systems for all buyers and sellers of electricity on nondiscriminatory terms; (2) ensure the reliability and adequacy of the regional electrical network",
    short="ERCOT independent organization", order=46.1,
    notes="entity_type other: not a state agency like the others. A power region must establish it and the PUC certifies it (Sec. 39.151(a), (c)). The statute calls it the independent organization for the ERCOT power region; its legal name and nonprofit status need a second source before check 2. branch field is a placeholder.")
rel("puc-oversees-ercot","public-utility-commission","ercot-independent-organization","oversees","tx-util-code-ch-39",
    "Utilities Code Sec. 39.151(d)","39.151",
    "is directly responsible and accountable to the commission. The commission has complete authority to oversee and investigate the independent organization's finances, budget, and operations",
    cond="It is directly responsible and accountable to the PUC, which can oversee and investigate its finances, budget and operations")
power("puc-approves-ercot-budget","public-utility-commission",
      "Reviews the ERCOT power region organization's entire proposed annual budget and may approve, disapprove or modify any item in it.",
      "statute","Tex. Util. Code sec. 39.151(d-1)","tx-util-code-ch-39","39.151",
      "submit to the commission the organization's entire proposed annual budget … may approve, disapprove, or modify any item included in a proposed budget",
      changed_by="Legislature (statute)")
rel("ercot-board-puc-and-ceo-members","ercot-independent-organization","ercot-independent-organization","member_of","tx-util-code-ch-39",
    "Utilities Code Sec. 39.151(g-1)(1), (3)","39.151",
    "two members of the commission as ex officio nonvoting members … the chief executive officer of the independent organization as an ex officio nonvoting member",
    count="Also on its board, without a vote: 2 PUC commissioners (one is the PUC's presiding officer) and the organization's chief executive",
    notes="Self-referencing row used to carry board membership. Sec. 39.151(g-1)(1)(A) requires one of the two commissioners to be the PUC's presiding officer.")
rel("ercot-board-counsellor-member","ercot-independent-organization","ercot-independent-organization","member_of","tx-util-code-ch-39",
    "Utilities Code Sec. 39.151(g-1)(2)","39.151",
    "the counsellor as an ex officio voting member representing residential and small commercial consumer interests",
    count="Also on its board, with a vote: the counsellor, representing residential and small commercial consumers",
    notes="Self-referencing row. 'Counsellor' is the statute's term; who that is needs a definition source.")
sunset("ercot-independent-organization","tx-util-code-ch-39","Utilities Code Sec. 39.151(n)","39.151",
    "subject to review under Chapter 325 … " + NOT_ABOLISHED + " … reviewed during the periods in which the Public Utility Commission of Texas is reviewed",
    "Reviewed under the Texas Sunset Act whenever the PUC is reviewed, but not abolished under it")

ent("ercot-board-selection-committee","ERCOT Board Selection Committee","committee","executive","appointed_board",
    "The committee selects members of the ERCOT power region organization's governing body and designates its chair and vice chair.",
    "tx-util-code-ch-39","Utilities Code Sec. 39.1513(d)","39.1513",
    "The committee shall select members eligible under Section 39.151 to serve on the governing body … shall designate the chair and vice chair of the governing body from those members",
    short="ERCOT board selection committee", order=46.2,
    notes="Branch field is a placeholder: its 3 members are appointed by the governor, the lieutenant governor and the speaker.")
for rid, who, ev in [("governor-appoints-ercot-selection-member","governor","one member appointed by the governor"),
                     ("lieutenant-governor-appoints-ercot-selection-member","lieutenant-governor","one member appointed by the lieutenant governor"),
                     ("speaker-appoints-ercot-selection-member","speaker-of-the-house","one member appointed by the speaker of the house of representatives")]:
    rel(rid, who, "ercot-board-selection-committee", "appoints", "tx-util-code-ch-39", "Utilities Code Sec. 39.1513(a)", "39.1513", ev,
        count="1 member")
rel("ercot-selection-committee-picks-board","ercot-board-selection-committee","ercot-independent-organization","appoints","tx-util-code-ch-39",
    "Utilities Code Secs. 39.151(g-1)(4) and 39.1513(d)","39.151",
    "eight members selected by the selection committee under Section 39.1513 … shall designate the chair and vice chair of the governing body from those members",
    count="8 board members", cond="The committee also designates the board's chair and vice chair from those members",
    notes="Sec. 39.151(g-1)(4) requires executive-level experience in finance, business, engineering, trading, risk management, law or electric market design.")

ent("texas-legislative-council","Texas Legislative Council","legislative_agency","legislative","mixed",
    "The Texas Legislative Council assists the Legislature in drafting proposed legislation and studies the functions and problems of state agencies.",
    "tx-gov-code-ch-323","Government Code Sec. 323.006(a)","323.006",
    "study and investigate the functions and problems of state departments, agencies, and officers … assist the legislature in drafting proposed legislation",
    short="Texas Legislative Council", acr="TLC", order=26)
for rid, who in [("lieutenant-governor-co-chairs-tlc","lieutenant-governor"),("speaker-co-chairs-tlc","speaker-of-the-house")]:
    rel(rid, who, "texas-legislative-council", "co_chairs", "tx-gov-code-ch-323", "Government Code Sec. 323.001(c)", "323.001",
        "The lieutenant governor and the speaker are joint chairs of the council.")
rel("lieutenant-governor-appoints-tlc-senators","lieutenant-governor","texas-legislative-council","appoints","tx-gov-code-ch-323",
    "Government Code Sec. 323.001(b)(4)","323.001",
    "six senators from various areas of the state appointed by the president of the senate",
    count="6 senators", notes="The statute says 'president of the senate'; the lieutenant governor is president of the Senate (Tex. Const. art. 4, sec. 16(b)).")
rel("speaker-appoints-tlc-members","speaker-of-the-house","texas-legislative-council","appoints","tx-gov-code-ch-323",
    "Government Code Sec. 323.001(b)(5)","323.001",
    "five other members of the house of representatives from various areas of the state appointed by the speaker",
    count="5 other House members")
rel("tlc-house-administration-chair-member","texas-legislative-council","texas-legislative-council","member_of","tx-gov-code-ch-323",
    "Government Code Sec. 323.001(b)(3)","323.001",
    "the chairman of the house administration committee",
    count="Also a member: the chair of the House Administration Committee", notes="Self-referencing row used to carry membership.")

ent("office-of-court-administration","Office of Court Administration","agency","judicial","n/a",
    "The Office of Court Administration is a state agency that operates under the direction and supervision of the Supreme Court and its chief justice.",
    "tx-gov-code-ch-72","Government Code Sec. 72.011(a)","72.011",
    "The office of court administration is an agency of the state and operates under the direction and supervision of the supreme court and the chief justice of the supreme court.",
    short="Office of Court Administration", acr="OCA", order=32,
    notes="How its administrative director is appointed was not found in Government Code ch. 72 as fetched; not entered.")
rel("supreme-court-oversees-oca","supreme-court","office-of-court-administration","oversees","tx-gov-code-ch-72",
    "Government Code Sec. 72.011(a)","72.011",
    "operates under the direction and supervision of the supreme court and the chief justice of the supreme court",
    cond="It operates under the direction and supervision of the Supreme Court and the chief justice")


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
