# Hand-curated entries. Every entry's details were read on source_url (and alt_sources).
# Fields not shown on the source are left empty.
OTR="https://www.ontheroute.co.za/your-garden-route-event-guide-1-october/"
MB="https://visitmosselbay.co.za/event/"
M=[]
def add(**k): M.append(k)
import datetime as _dtm
HORIZON=(_dtm.date.today()+_dtm.timedelta(days=183)).isoformat()  # rolling end for weekly/recurring series

# ---------------- Garden Route / Mossel Bay / Oudtshoorn ----------------
add(title="Wilderness Arts Festival",category="festival",start_date="2026-10-08",end_date="2026-10-11",time="09:00-17:00",town="Wilderness",venue="Fairy Knowe Hotel & venues across the village",venue_address="1 Dumbleton Road, Wilderness",price_from="",ticket_url="",source_url=OTR,source_name="On The Route (Garden Route event guide)",alt_sources=["https://www.wildernessartfestival.co.za/"],notes="Visual art, music, performance and literature; open to the public.")
add(title="Hemelruim – desert disco open-air concert (Spoegwolf, Tasché, Noemwoord)",category="concert",start_date="2026-10-10",time="Gates 17:00, music 18:00",town="Oudtshoorn",venue="Oudtshoorn Sports Grounds (REC)",price_from="R295",ticket_url="",source_url=OTR,source_name="On The Route (Garden Route event guide)",alt_sources=["https://www.diehoorn.com/nuus/hemelruim-bring-woestyn-disko/"],notes="Tickets at Computicket, Checkers, Shoprite, Usave; cheaper in advance. Klein Karoo, listed in Garden Route guide.")
add(title="Knysna RnB, Soul and Afro-Pop 2026",category="festival",start_date="2026-10-10",time="10:00-22:00",town="Knysna",venue="Loerie Park",venue_address="",price_from="R150",ticket_url="",source_url="https://www.toodoo.co.za/knysna-rnb-soul-and-afro-pop-2026/",source_name="toodoo.co.za",alt_sources=[],notes="Full-day R&B/soul/Afro-pop festival; tickets via Computicket per listing.")
add(title="RE/MAX 10th Garden Route Kite Festival",category="festival",start_date="2026-10-18",time="09:30",town="Sedgefield",venue="Scarab Village",venue_address="",price_from="",ticket_url="",source_url="https://www.visitknysna.co.za/whats-on/events/garden-route-kite-festival-3/",source_name="Visit Knysna",alt_sources=[OTR,"https://www.toodoo.co.za/garden-route-kite-festival-2026/"],notes="International kite flyers, family day.")
add(title="Magnificent Movie Music – Carpe Musicam! Concert Orchestra & Choir",category="concert",start_date="2026-10-11",time="15:30-19:00",town="Mossel Bay",venue="Dias Museum",venue_address="1 Market Street, Mossel Bay",price_from="",ticket_url="https://paystack.com/buy/11oct-mmm",source_url=MB+"magnificent-movie-music/",source_name="Visit Mossel Bay (tourism calendar)",alt_sources=[],notes="Film scores performed live (the Sedgefield show on 4 Oct was R180).")
for d in ["2026-10-10","2026-10-17","2026-10-24","2026-10-31"]:
    add(title="Misty Valley Octoberfest",category="festival",start_date=d,time="09:00",town="Mossel Bay",venue="Misty Valley Farm",venue_address="Misty Valley Farm, Brandwacht, Mossel Bay",price_from="Free entry",ticket_url="",source_url=MB+"misty-valley-octoberfest/"+d+"/",source_name="Visit Mossel Bay (tourism calendar)",alt_sources=[OTR],notes="Craft beer, food, live music; runs on Saturdays in October.")
add(title="Louvain Burn Music & Arts Festival",category="festival",start_date="2026-11-06",end_date="2026-11-09",time="",town="Oudtshoorn",venue="Louvain Guest Farm",price_from="R1380",ticket_url="https://louvainburnkaroo.com/buytickets/",source_url="https://louvainburnkaroo.com/buytickets/",source_name="Louvain Burn (official site)",alt_sources=[OTR],notes="Camping festival; full passes incl. 3 nights camping (Round 2 price). No day passes.")
add(title="Leisure Isle Festival 2026",category="festival",start_date="2026-11-07",end_date="2026-11-08",time="Sat 09:00-17:00, Sun 10:00-15:00",town="Knysna",venue="Leisure Isle",venue_address="",price_from="",ticket_url="",source_url="https://www.visitknysna.co.za/whats-on/events/2026-leisure-isle-festival/",source_name="Visit Knysna",alt_sources=[OTR,"https://www.leisureisleknysna.co.za/the-leisure-isle-festival/"],notes="21st charity festival: stalls, food, family fun, fun run/walk.")
add(title="Eden Fest 2026",category="festival",start_date="2026-11-07",time="08:00-19:00",town="Mossel Bay",venue="Die Gat",venue_address="Mayixhale Street, KwaNonqaba, Mossel Bay",price_from="",ticket_url="",source_url=MB+"eden-fest-2026/",source_name="Visit Mossel Bay (tourism calendar)",alt_sources=[],notes="Music, sport, vehicles and food festival.")
add(title="MosJazz 2026",category="festival",start_date="2026-11-26",end_date="2026-11-29",time="All day",town="Mossel Bay",venue="Santos Beach (De Bakke Santos Beach Resort)",venue_address="Santos Beach, Mossel Bay",price_from="",ticket_url="",source_url=MB+"mosjazz-2026/",source_name="Visit Mossel Bay (tourism calendar)",alt_sources=[OTR],notes="11th year: jazz, Afrobeat, soul and R&B on the beachfront.")
add(title="Plett Rage 2026",category="festival",start_date="2026-11-27",end_date="2026-12-03",time="",town="Plettenberg Bay",venue="Plettenberg Bay Main Beach",price_from="R1900",ticket_url="https://plettrage.howler.co.za/plettrage26",source_url="https://plettrage.howler.co.za/plettrage26",source_name="Howler",alt_sources=["https://www.plett-tourism.co.za/events/plett-rage-2026/",OTR],notes="School-leavers' festival.")
add(title="Matriekbaai 2026",category="festival",start_date="2026-11-27",end_date="2026-12-05",time="",town="Mossel Bay",venue="Diaz Hotel and Resort",venue_address="1 Beach East Blvd, Die Voor Bay, Mossel Bay",price_from="Free (registration)",ticket_url="https://www.howler.co.za/matriekbaai2026",source_url=MB+"matriekbaai-2026/",source_name="Visit Mossel Bay (tourism calendar)",alt_sources=["https://www.howler.co.za/matriekbaai2026",OTR],notes="School-leavers' festival, ages 18-22.")
add(title="AmfiHart 2026 (incl. Spoegwolf)",category="festival",start_date="2026-12-04",end_date="2026-12-05",time="",town="Hartenbos",venue="ATKV Hartenbos Amphitheatre",venue_address="169 Majuba Avenue, Hartenbos",price_from="R175",ticket_url="https://www.howler.co.za/AmfiHart26",source_url="https://www.howler.co.za/AmfiHart26",source_name="Howler",alt_sources=[MB+"amfihart-2026/",OTR],notes="5th AmfiHart: artists over 4-5 Dec, funfair, food stalls, market.")
add(title="Garden Route Rare Plant Festival",category="festival",start_date="2026-12-12",end_date="2026-12-13",time="",town="George",venue="Garden Route Botanical Garden",venue_address="",price_from="",ticket_url="",source_url=OTR,source_name="On The Route (Garden Route event guide)",alt_sources=[],notes="Third annual gathering for collectors of rare plants (not a music event).")
add(title="Float Fest SA – Groot Brak 2026",category="festival",start_date="2026-12-18",time="09:00-20:00",town="Groot Brak",venue="Suiderkruis Beach picnic area",venue_address="Suiderkruis Beach, Great Brak River",price_from="R250",ticket_url="https://weticket.co.za/event/details/1000189-float-fest-groot-brak",source_url=MB+"float-festival-grootbrak/",source_name="Visit Mossel Bay (tourism calendar)",alt_sources=["https://www.toodoo.co.za/float-fest-groot-brak-2026/",OTR],notes="River floating, live music and DJs. Price per adult as listed on toodoo.")
add(title="Hartenbos GrootFees: AiG-Buitelug",category="festival",start_date="2026-12-19",time="19:00-23:00 (gates 17:00)",town="Hartenbos",venue="ATKV Hartenbos Amphitheatre",venue_address="169 Majuba Avenue, Hartenbos",price_from="R295",ticket_url="https://itickets.co.za/events/486560",source_url="https://itickets.co.za/events/486560",source_name="iTickets",alt_sources=[MB+"aig-buitelug-hartenbos-grootfees/","https://afrmusieknuus.co.za/2026/08/27/betify-hartenbos-grootfees-2026-nog-groter-die-jaar/"],notes="Demi Lee Moore, Ruhan du Toit, Ricus Nel, Jo Black, Refentse, Barto, Juanita du Plessis, JACOBUS, Juan Boucher. Kids under 13 R150.")
add(title="Hartenbos GrootFees: Alternatief is Groot",category="festival",start_date="2026-12-29",time="16:00",town="Hartenbos",venue="ATKV Hartenbos Amphitheatre",venue_address="169 Majuba Avenue, Hartenbos",price_from="R295",ticket_url="",source_url=MB+"alternatief-is-groot-hartenbos-groot-fees/",source_name="Visit Mossel Bay (tourism calendar)",alt_sources=["https://afrmusieknuus.co.za/2026/08/27/betify-hartenbos-grootfees-2026-nog-groter-die-jaar/"],notes="JACOBUS, ONS, Die Heuwels Fantasties, Francois van Coke, Spoegwolf, Droomsindroom, G-String. Price per afrmusieknuus (general access).")
add(title="Hartenbos GrootFees: GrootJol (New Year's Eve)",category="festival",start_date="2026-12-31",time="19:00-23:00 (gates 17:00)",town="Hartenbos",venue="ATKV Hartenbos Amphitheatre",venue_address="169 Majuba Avenue, Hartenbos",price_from="R295",ticket_url="https://itickets.co.za/register/new/486562",source_url="https://itickets.co.za/register/new/486562",source_name="iTickets",alt_sources=[MB+"groot-jol-hartenbos-groot-fees/","https://afrmusieknuus.co.za/2026/08/27/betify-hartenbos-grootfees-2026-nog-groter-die-jaar/"],notes="Brendan Peyper, Robbie Wessels, Appel, Bernice West, Monique Steyn, Liezel Pieters, Danny Smoke, Chris Steyn.")
add(title="Punt in die Wind Kunste-Week (arts festival)",category="festival",start_date="2026-12-19",end_date="2026-12-26",time="",town="Mossel Bay",venue="Mossel Bay Stadsaal (Town Hall)",venue_address="Mossel Bay Town Hall, Mossel Bay",price_from="",ticket_url="https://itickets.co.za/events/486614",source_url="https://itickets.co.za/events/486614",source_name="iTickets",alt_sources=[],notes="Multi-day access; Afrikaans music, theatre and kids' shows.")
for iid,title,d,t in [("486591x","",None,None)]: pass
for iid,title,d,t in [("486199","Steve Hofmeyr – Punt in die Wind","2026-12-20","20:00"),("486200","Marion Holm – Punt in die Wind","2026-12-21","10:00"),("486592","Bobby van Jaarsveld – Punt in die Wind","2026-12-23","20:00"),("486213","Magda & Erhard Louw – Punt in die Wind","2026-12-24","13:00"),("486215","Klipwerf (langarm dance) – Punt in die Wind","2026-12-26","20:00")]:
    add(title=title,category="concert",start_date=d,time=t,town="Mossel Bay",venue="Mossel Bay Stadsaal (Town Hall)",venue_address="Mossel Bay Town Hall, Mossel Bay",price_from="",ticket_url="https://itickets.co.za/events/"+iid,source_url="https://itickets.co.za/events/"+iid,source_name="iTickets",alt_sources=[],notes="Part of Punt in die Wind Kunste-Week.")
# ReedValley concerts (Visit Mossel Bay calendar)
RV=dict(town="Mossel Bay",venue="ReedValley",venue_address="ReedValley Farm, R327, Mossel Bay",source_name="Visit Mossel Bay (tourism calendar)",ticket_url="",alt_sources=[])
for slug,title,d,price in [("jo-black-live-at-reedvalley","Jo Black Live at ReedValley","2026-10-10","R220"),("the-rivertones-at-reedvalley","The Rivertones at ReedValley","2026-10-30","R250"),("jakkie-louw-live-at-reedvalley","Jakkie Louw Live at ReedValley","2026-11-07",""),("dozi-live","Dozi Live at ReedValley","2026-11-13",""),("christia-visser-live","Christia Visser Live at ReedValley","2026-11-14",""),("amy-winehouse-tribute-at-reedvalley","Amy Winehouse Tribute at ReedValley","2026-11-27","R200"),("see-sand-live","See & Sand Live at ReedValley","2026-12-14",""),("chera-lee-live","Chera Lee Live at ReedValley","2026-12-15",""),("ballyhoo-live","Ballyhoo Live at ReedValley","2026-12-17",""),("mathys-roets-live-at-reedvalley","Mathys Roets Live at ReedValley","2026-12-19","R250"),("refentse-live-at-reedvalley","Refentse Live at ReedValley","2026-12-20","R295"),("roan-ash-live-at-reedvalley","Roan Ash Live at ReedValley","2026-12-21","R350"),("tribute-to-elvis-at-reedvalley","Tribute to Elvis Presley (James Marais & Monique Cassells) at ReedValley","2026-12-22","R200"),("joshua-na-die-reen-live-at-reedvalley","Joshua na die Reën Live at ReedValley","2026-12-23","R270"),("jaun-boucher-live-at-reedvalley","Juan Boucher Live at ReedValley","2026-12-26","R350"),("glaskas-live-at-reedvalley","Glaskas Live at ReedValley","2026-12-28","R280"),("masters-of-rock-mark-haze-group","Masters of Rock – Mark Haze & Group (NYE) at ReedValley","2026-12-31","R450"),("tribute-to-neil-diamond-at-reedvalley-2","Tribute to Neil Diamond at ReedValley","2027-01-04","R300"),("tribute-to-neil-diamond-at-reedvalley-3","Tribute to Neil Diamond at ReedValley","2027-01-05","R300")]:
    add(title=title,category="concert",start_date=d,time="20:00",price_from=price,source_url=MB+slug+"/",notes="",**RV)
# Howler – Garden Route
H="Howler"
add(title="Get Lucky Summer (Beacon Isle) Plett – Matthew Mole & friends (Edition 1)",category="concert",start_date="2026-12-20",time="",town="Plettenberg Bay",venue="Beacon Isle Resort",venue_address="Beacon Island Crescent, Plettenberg Bay",price_from="R180",ticket_url="https://www.howler.co.za/GLSBI1",source_url="https://www.howler.co.za/GLSBI1",source_name=H,alt_sources=[],notes="")
add(title="Get Lucky Summer (Beacon Isle) Plett – Prime Circle & Lee Cole (Edition 2)",category="concert",start_date="2026-12-27",time="15:00-21:00",town="Plettenberg Bay",venue="Beacon Isle Resort",venue_address="Beacon Island Crescent, Plettenberg Bay",price_from="R180",ticket_url="https://www.howler.co.za/GLSBI2",source_url="https://new-ux.howler.co.za/events/get-lucky-summer-beacon-isle-plett-ft-prime-circle-lee-cole-edition-2-1074",source_name=H,alt_sources=["https://www.howler.co.za/GLSBI2"],notes="Lawns at Beacon Island.")
add(title="Get Lucky Summer (Beacon Isle) Plett – Will Linley & friends (Edition 3)",category="concert",start_date="2027-01-03",time="",town="Plettenberg Bay",venue="Beacon Isle Resort",venue_address="Beacon Island Crescent, Plettenberg Bay",price_from="R180",ticket_url="https://www.howler.co.za/GLSBI3",source_url="https://www.howler.co.za/GLSBI3",source_name=H,alt_sources=[],notes="")
add(title="Get Lucky Summer Plett (Beacon Isle) – GoodLuck, Veranda Panda & Amy Tjasink (Edition 4)",category="concert",start_date="2027-01-10",time="",town="Plettenberg Bay",venue="Beacon Isle Resort",venue_address="Beacon Island Crescent, Plettenberg Bay",price_from="R180",ticket_url="https://www.howler.co.za/GLSBI4",source_url="https://www.howler.co.za/GLSBI4",source_name=H,alt_sources=["https://new-ux.howler.co.za/events/get-lucky-summer-plett-beacon-isle-goodluck-veranda-panda-amy-tjasink-edition-4-9d88"],notes="")
add(title="Plett NYE Festival – GoodLuck, The Parlotones, Booshle G & Saxby Twins (Get Lucky Summer NYE)",category="festival",start_date="2026-12-31",end_date="2027-01-01",time="Gates 17:00, music until 01:00",town="Plettenberg Bay",venue="Plett Rugby Club",price_from="R320",ticket_url="https://www.howler.co.za/GLSNYE26",source_url="https://www.howler.co.za/GLSNYE26",source_name=H,alt_sources=["https://www.plett-tourism.co.za/events/get-lucky-summer-nye-2026/"],notes="Under 18s must be accompanied by an adult.")
add(title="Get Lucky Summer Knysna – GoodLuck, The Parlotones, Booshle G, Veranda Panda & Lee Cole",category="concert",start_date="2026-12-29",time="15:00-21:30",town="Knysna",venue="Loerie Park Sports Grounds",venue_address="George Rex Drive, Knysna",price_from="R180",ticket_url="https://www.howler.co.za/glsknysna26",source_url="https://www.howler.co.za/events/get-lucky-summer-knsyna-ft-goodluck-the-parlotones-booshle-g-veranda-panda-lee-cole-72a0",source_name=H,alt_sources=["https://www.howler.co.za/glsknysna26"],notes="Kids U12 R180; family of 4 R280; early bird R300.")
add(title="Wanderbay NYE 2026 (Zakes Bantwini & more)",category="festival",start_date="2026-12-31",end_date="2027-01-01",time="17:00",town="Plettenberg Bay",venue="Cairnbrogie",venue_address="Plettenberg Bay Airport Road, Kranshoek, Plettenberg Bay",price_from="R575",ticket_url="https://www.howler.co.za/wanderbaynye2026",source_url="https://www.howler.co.za/wanderbaynye2026",source_name=H,alt_sources=["https://www.plett-tourism.co.za/events/wanderbay-nye-2026/","http://wanderbay.co.za/","https://festival101.co.za/events/wanderbay-nye-festival-2026-plettenberg-bay/"],notes="Electronic music (Afro house to disco), 18+.")
add(title="Wanderbay: Sexy Groovy Love showcase",category="festival",start_date="2026-12-28",time="",town="Plettenberg Bay",venue="Cairnbrogie",venue_address="Plettenberg Bay Airport Road, Kranshoek, Plettenberg Bay",price_from="",ticket_url="http://wanderbay.co.za/",source_url="http://wanderbay.co.za/",source_name="Wanderbay (official site)",alt_sources=[],notes="Season pass covers 28 Dec showcase and NYE.")
add(title="Wild Spirit Festival of Friends",category="festival",start_date="2026-12-28",end_date="2027-01-02",time="Gates 12:00-17:00 on 28 Dec",town="Nature's Valley",venue="Wild Spirit Lodge & Backpackers",venue_address="R102 Nature's Valley Road, The Crags",price_from="",ticket_url="https://www.wildspiritfestival.co.za/apply",source_url="https://www.wildspiritfestival.co.za/",source_name="Wild Spirit Festival (official site)",alt_sources=[OTR],notes="11th annual 5-day New Year camping festival: music, art, workshops. Line-up due Nov 2026.")

add(title="Bundu Bashers – psychedelic underground festival",category="festival",start_date="2026-12-30",end_date="2027-01-02",time="12:00 30 Dec – 19:00 2 Jan",town="Tsitsikamma",venue="Tannehof Guest farm",venue_address="Farm Rd, Bluelilliesbush, Tsitsikamma, 6308",price_from="R270",ticket_url="https://www.howler.co.za/BUNDUBASHERS",source_url="https://www.howler.co.za/BUNDUBASHERS",source_name="Howler",alt_sources=[],notes="Psytrance camping festival, 18+. Map pin is approximate (Tsitsikamma area, placed at Storms River).")

# ---------------- Markets & local finds (added 6 Oct 2026) ----------------
import datetime as _dt
def _dates(start,end,weekdays,skip=()):
    d=_dt.date.fromisoformat(start); e=_dt.date.fromisoformat(end); out=[]
    while d<=e:
        if d.weekday() in weekdays and d.isoformat() not in skip: out.append(d.isoformat())
        d+=_dt.timedelta(days=1)
    return out
SAT,WED,SUN=5,2,6
OEV="https://www.oev.co.za/wp-content/uploads/Night-Markets-Application-for-Stall-Space-December-2026-15.09.26.pdf"

occ=_dates("2026-10-10",HORIZON,[SAT])
add(title="Wild Oats Community Farmers' Market",category="market",start_date=occ[0],end_date=occ[-1],occurrences=occ,recurrence="Every Saturday, 07:30-12:00 (summer hours)",
    time="07:30-12:00",town="Sedgefield",venue="Wild Oats Community Farmers' Market",venue_address="Western outskirts of Sedgefield, cnr N2 & Jan van Riebeeck St (at Swartvlei)",
    price_from="Free entry",ticket_url="",source_url="https://www.wildoatsmarket.co.za/",source_name="Wild Oats Market (official site)",
    alt_sources=["https://www.georgeherald.com/Whatson","https://www.toodoo.co.za/wild-oats-community-farmers-market/"],
    notes="Producer-only farmers' market since 1999: fresh produce, meats, cheeses, breads, breakfast. Open rain or shine; Facebook page confirms high-season hours.",
    lat=-34.009806,lng=22.778306,geo_source="event page")
occ=_dates("2026-10-10",HORIZON,[SAT])
add(title="Sedgefield Mosaic Market",category="market",start_date=occ[0],end_date=occ[-1],occurrences=occ,recurrence="Every Saturday from 08:00",
    time="08:00",town="Sedgefield",venue="Mosaic Village & Outdoor Market",venue_address="1.5 km west of Sedgefield at the Engen petrol station, N2",
    price_from="Free entry",ticket_url="",source_url="https://www.toodoo.co.za/the-sedgefield-mosaic-market/",source_name="toodoo.co.za",
    alt_sources=["https://www.visitknysna.co.za/experiences/food-drink/discover-the-markets-of-the-greater-knysna-area/"],
    notes="Crafts, art, food stalls, coffee and live music next to Wild Oats. Pet friendly (on lead).")
occ=_dates("2026-10-10","2026-12-31",[SAT])
add(title="Harkerville Saturday Market",category="market",start_date=occ[0],end_date=occ[-1],occurrences=occ,recurrence="Every Saturday, 08:00-12:00",
    time="08:00-12:00",town="Plettenberg Bay",venue="Harkerville Saturday Market",venue_address="N2 between Plettenberg Bay and Knysna (Harkerville)",
    price_from="Free entry",ticket_url="",source_url="https://showme.co.za/plett/event/harkerville-saturday-market/",source_name="ShowMe Plettenberg Bay",
    alt_sources=["https://www.harkervillemarket.co.za/","https://www.visitknysna.co.za/experiences/food-drink/discover-the-markets-of-the-greater-knysna-area/"],
    notes="Weekly country market: artisan breads, farm produce, cheeses, crafts, breakfast. ShowMe lists Saturdays to 31 Dec 2026.")
occ=_dates("2026-10-07",HORIZON,[WED])
add(title="The Wednesday Market at Old Nick Village",category="market",start_date=occ[0],end_date=occ[-1],occurrences=occ,recurrence="Every Wednesday, 09:00-14:00",
    time="09:00-14:00",town="Plettenberg Bay",venue="Old Nick Village",venue_address="N2, 3 km east of Plettenberg Bay",
    price_from="Free entry",ticket_url="",source_url="https://oldnickvillage.co.za/merchants/the-old-nick-midweek-market/",source_name="Old Nick Village (official site)",
    alt_sources=["https://showme.co.za/plett/event/mid-week-market-at-old-nick-village/"],
    notes="Farmers, bakers and artisans: organic produce, meat and dairy, breads, crafts.")
occ=_dates("2026-10-10",HORIZON,[SAT])
add(title="Outeniqua Family Market",category="market",start_date=occ[0],end_date=occ[-1],occurrences=occ,recurrence="Every Saturday, 08:00-14:00",
    time="08:00-14:00",town="George",venue="Outeniqua Family Market",venue_address="Outeniqua Farm, N2 opposite Garden Route Mall, George",
    price_from="Free entry",ticket_url="",source_url="https://www.outeniquafamilymarket.co.za/",source_name="Outeniqua Family Market (official site)",
    alt_sources=["https://visitgeorge.co.za/directory/outeniqua-family-market/"],
    notes="130+ food and craft stalls, live entertainment, nursery and kids' play park. Car boot sale every first Saturday of the month.")
occ=["2026-10-10","2026-10-24","2026-11-07","2026-11-21","2026-12-05","2026-12-19"]
add(title="Saturday Market at Johnson's Post",category="market",start_date=occ[0],end_date=occ[-1],occurrences=occ,recurrence="Every second Saturday, 08:00-12:00",
    time="08:00-12:00",town="Mossel Bay",venue="Johnson's Post, Voelvlei",venue_address="Between Vleesbaai and Gouritsmond, Mossel Bay district",
    price_from="",ticket_url="",source_url=MB+"saturday-market-at-johnsons-post-2/2026-10-10/",source_name="Visit Mossel Bay (tourism calendar)",
    notes="Country market at a family store: coffee, cakes, pancakes, wors, gifts and shopping stalls. Map pin approximate (Mossel Bay).")
occ=["2026-10-14","2026-10-28"]
add(title="DanaBay Arts & Crafts Mini Market",category="market",start_date=occ[0],end_date=occ[-1],occurrences=occ,recurrence="14 & 28 October (Mossel Bay Arts Month)",
    time="09:00-16:00",town="Mossel Bay",venue="DanaBay Community Hall",venue_address="Distans Street, DanaBay, Mossel Bay",
    price_from="",ticket_url="",source_url=MB+"arts-craft-mini-market/2026-10-14/",source_name="Visit Mossel Bay (tourism calendar)",
    notes="Local artists' work for sale plus food vendors.")
occ=["2026-10-30","2026-10-31","2026-11-27","2026-11-28"]
add(title="Kaia Market Collective – Monthly Makers Market",category="market",start_date=occ[0],end_date=occ[-1],occurrences=occ,recurrence="Monthly (last Friday & Saturday): 30-31 Oct, 27-28 Nov",
    time="Fri 15:00-20:00",town="Mossel Bay",venue="Market Café",venue_address="8 Market Street, Mossel Bay",
    price_from="",ticket_url="",source_url=MB+"kaia-market-collective/",source_name="Visit Mossel Bay (tourism calendar)",
    alt_sources=[MB+"kaia-market-collective-2/",MB+"kaia-market-collective-3/",MB+"kiara-market-collective-2/"],
    notes="Local makers, artisanal products, fresh produce, live music and family fun.")
add(title="Hart van Harte Kersmark 2026 (Christmas Market)",category="market",start_date="2026-11-27",end_date="2027-01-02",time="09:00-17:00",
    town="Hartenbos",venue="Hart van Harte Kersmark",venue_address="Cnr Louis Fourie Rd & Kaap de Goede Hoop St, Hartenbos",
    price_from="",ticket_url="",source_url=MB+"hart-van-harte-kersmark-2026/",source_name="Visit Mossel Bay (tourism calendar)",
    notes="Festive seaside Christmas market: handmade gifts, local treasures, festive treats.")
add(title="Garden Route Festive Gift Market (Hartenbos)",category="market",start_date="2026-12-05",end_date="2027-01-03",time="09:00-18:00",
    town="Hartenbos",venue="Garden Route Gift Market",venue_address="Cnr Onderbos & Witteboom Streets, Hartenbos",
    price_from="",ticket_url="",source_url=MB+"garden-route-festive-market/",source_name="Visit Mossel Bay (tourism calendar)",
    notes="Holiday gift market for local products and brands during the December season.")
add(title="Mossel Bay Street Market (December night market)",category="market",start_date="2026-12-16",time="16:00-22:00",town="Mossel Bay",
    venue="Marsh Street",venue_address="Marsh Street, Mossel Bay",price_from="",ticket_url="",source_url=MB+"marsh-street-night-market-2026/",source_name="Visit Mossel Bay (tourism calendar)",
    alt_sources=[OEV],
    notes="Annual Marsh Street night market; festive atmosphere with stalls. Visit Mossel Bay lists 16:00-22:00.")
add(title="Hartenbos Night Market 1",category="market",start_date="2026-12-18",time="16:00-22:00",town="Hartenbos",
    venue="Onderbos Street / Joubert Park",venue_address="Onderbos Street & Joubert Park, Hartenbos",price_from="",ticket_url="",source_url=MB+"hartenbos-night-market-2026/",source_name="Visit Mossel Bay (tourism calendar)",
    alt_sources=[OEV,"https://www.oev.co.za/wp-content/uploads/AANDMARKTE-Besprekingsaansoek-DESEMBER-2026.pdf"],
    notes="Hartenbos Aandmark night market. Visit Mossel Bay lists Onderbos Street, 16:00-22:00.")
add(title="The Goods Shed December Market",category="market",start_date="2026-12-19",time="",town="Mossel Bay",
    venue="The Goods Shed",venue_address="",price_from="",ticket_url="",source_url=OEV,source_name="Mossel Bay festive markets (stall application, oev.co.za)",
    notes="Listed with the December night markets. Trading times not published on the source.")
add(title="Hartenbos Night Market 2",category="market",start_date="2026-12-23",time="16:00-22:00",town="Hartenbos",
    venue="Onderbos Street / Joubert Park",venue_address="Onderbos Street & Joubert Park, Hartenbos",price_from="",ticket_url="",source_url=MB+"hartenbos-night-market-2/",source_name="Visit Mossel Bay (tourism calendar)",
    alt_sources=[OEV,"https://www.oev.co.za/wp-content/uploads/AANDMARKTE-Besprekingsaansoek-DESEMBER-2026.pdf"],
    notes="Second Hartenbos Aandmark night market. Visit Mossel Bay lists 16:00-22:00.")
occ=_dates("2026-12-12","2027-01-02",[0,1,2,3,4,5],skip=("2026-12-25",))
add(title="Let's Love Local Gift Market at Redberry Farm",category="market",start_date="2026-12-12",end_date="2027-01-02",occurrences=occ,
    recurrence="Mon-Sat 09:00-16:00, 12 Dec 2026 - 2 Jan 2027 (closed Sundays & Christmas Day)",time="09:00-16:00",
    town="George",venue="Redberry Farm (marquee)",venue_address="Geelhoutboom Road, Blanco, George",price_from="",ticket_url="",
    source_url="https://letslovelocal.co.za/",source_name="Let's Love Local Gift Market (official site)",
    notes="One of SA's largest holiday markets: 220+ vendors of handmade SA gifts, decor and crafts, hosted by Boerevintage at Redberry Farm.")
occ=_dates("2026-12-05","2026-12-19",[0,1,2,3,4,5])
add(title="Outeniqua Kersmark 2026 (Christmas Market)",category="market",start_date="2026-12-05",end_date="2026-12-19",occurrences=occ,
    recurrence="Daily 09:00-18:00, 5-19 Dec (closed Sundays)",time="09:00-18:00",
    town="George",venue="NG Moedergemeente Kerksaal",venue_address="Courtenay Street, George",price_from="Free entry",ticket_url="",
    source_url="https://allevents.in/george/outeniqua-kersmark/200030596855013",source_name="AllEvents (Facebook-indexed event)",
    notes="One of the Garden Route's popular annual Christmas markets: handmade gifts, decorations, treats, jewellery and fashion.")
add(title="SPOILT Knysna Gift Fair 2026",category="market",start_date="2026-11-20",end_date="2026-11-21",time="Fri 09:00-18:00, Sat 09:00-16:00",
    town="Knysna",venue="Villa Castollini",venue_address="Brenton-on-Sea, Knysna",price_from="R50",ticket_url="https://www.quicket.co.za/events/375254-spoilt-knysna-gift-fair-2026/",
    source_url="https://www.visitknysna.co.za/whats-on/events/spoilt-knysna-gift-fair-2026/",source_name="Visit Knysna",
    notes="Summer gift fair: local brands, boutique fashion, festive gifts; coffee by Ile de Pain and ESCAPE Wine tastings. Kids under 12 free.")
add(title="Carpe Musicam! Magnificent Movie Music (George)",category="concert",start_date="2026-10-09",time="19:00",town="George",
    venue="Laerskool George-Suid",venue_address="",price_from="R180",ticket_url="https://carpemusicam.co.za/",
    source_url="https://www.georgeherald.com/Whatson",source_name="George Herald (What's On)",
    notes="Concert orchestra & choir play film music. Adults R180, scholars R60.")
import json as _json, os as _os, re
HER=_json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)),"herald_data.json")))
_eo=HER["occ"]["Etensuurkonsert in Moederkerk"]
add(title="Etensuurkonserte: weekly lunch-hour concerts in the Moederkerk",category="concert",start_date=_eo[0],end_date=_eo[-1],occurrences=_eo,
    recurrence="Every Wednesday, 13:10 (about 50 minutes)",time="13:10",town="George",
    venue="NG Moedergemeente (Moederkerk)",venue_address="Courtenay Street, George",price_from="Free entry (donations welcome)",ticket_url="",
    source_url="https://www.georgeherald.com/Whatson",source_name="George Herald (What's On)",
    notes="Weekly lunch-hour concert series. The spring season opens on 7 Oct with organist Gerrit Jordaan and the NG Kerk Hartenbos choir (cond. Marianne Rust). Dates as listed in the George Herald diary.",
    _img=HER["img"]["Etensuurkonserte lente reeks skop af"])

# ---------------- Fun runs & walks (added 6 Oct 2026) ----------------
add(title="MossMarch 2026 – community walk",category="funrun",start_date="2026-10-10",time="Registration from 07:00",town="Hartenbos",
    venue="Hartenbos Seefront",venue_address="156 Paardekraal Ave, Hartenbos",price_from="Free (bring a food/sock donation)",ticket_url="",
    source_url=MB+"moss-march-2026/",source_name="Visit Mossel Bay (tourism calendar)",
    notes="Walk with purpose, part of the Mossel Bay Sport and Recreation Festival; open to all. Donations of non-perishable food and socks instead of an entry fee.")
add(title="Redberry Farm Trail Run (5 km / 9 km) for Up with Down's",category="funrun",start_date="2026-10-17",time="Entry from 07:15, start 08:00",town="George",
    venue="Redberry Farm",venue_address="Geelhoutboom Road, Blanco, George",price_from="R30",ticket_url="",
    source_url="https://www.redberryfarm.co.za/whats-on/",source_name="Redberry Farm (official site)",
    notes="Fun trail run through strawberry and kiwi fields; not timed or accredited. 5 km R30, 9 km R50, entry on the day. No dogs.")
add(title="Eden Meander 10 km / 5 km Fun Run & Walk",category="funrun",start_date="2026-10-24",time="07:00",town="George",
    venue="Eden Meander Shopping Centre",venue_address="Eden Meander, George",price_from="R125",ticket_url="",
    source_url="https://www.toodoo.co.za/eden-meander-fun-run-walk-2026/",source_name="toodoo.co.za",
    notes="Fun run/walk in support of Carpe Diem School; entries via Entry Ninja.")
add(title="Firefly Night Run by Gracehill College (10 / 5 / 3 km)",category="funrun",start_date="2026-10-30",time="Evening",town="George",
    venue="Garden Route Botanical Garden – Lapa",venue_address="49 Caledon St, Campher's Drift, George",price_from="R50",ticket_url="https://www.entryninja.com/events/84531-firefly-night-run",
    source_url="https://www.entryninja.com/events/84531-firefly-night-run",source_name="Entry Ninja",
    notes="Family trail run/walk raising funds for a school bus; picnic in the gardens afterwards. 3 km run/walk from R50, 5 km R60-R80, 10 km R120.")
add(title="Steps of Courage Walk (4.1 km)",category="funrun",start_date="2026-10-31",time="08:00 (registration from 06:30)",town="Mossel Bay",
    venue="Milkwood Primary School grounds",venue_address="Muir Street, Mossel Bay",price_from="R50",ticket_url="",
    source_url=MB+"steps-of-courage-walk/",source_name="Visit Mossel Bay (tourism calendar)",
    notes="Relaxed, non-competitive community wellness walk; wear blue and pink. Children under 12 free.")
add(title="Rave Run 4 km with a live DJ (Gobi Hybrid Games)",category="funrun",start_date="2026-10-31",time="08:00",town="George",
    venue="Deja Vu Equestrian",venue_address="",price_from="R100",ticket_url="",
    source_url="https://www.toodoo.co.za/rave-run-4km-gobi-hybrid-games-george/",source_name="toodoo.co.za",
    alt_sources=["https://visitgeorge.co.za/events/"],
    notes="Run, walk and dance 4 km with a live DJ, part of the Gobi Hybrid Games; for runners, walkers and families.")
add(title="Knysna Waterfront Half Marathon & 5 km Fun Run",category="funrun",start_date="2026-11-14",time="21.1 km 07:00; 10 km & 5 km 07:15",town="Knysna",
    venue="Knysna Waterfront",venue_address="21 Waterfront Dr, Knysna",price_from="R65",ticket_url="https://www.entryninja.com/events/84135",
    source_url="https://www.entryninja.com/events/84135",source_name="Entry Ninja",
    alt_sources=["https://www.visitknysna.co.za/whats-on/events/waterfront-half-marathon/"],
    notes="Scenic road race with a 5 km fun run for friends and family (no temp licence needed); 10 km R125, 21.1 km R145.")
add(title="KMC Nite Race (10 km & 5 km fun run/walk)",category="funrun",start_date="2026-12-16",time="18:00",town="Knysna",
    venue="Knysna Marathon Club House, Loerie Park",venue_address="George Rex Drive, Knysna",price_from="R65",ticket_url="",
    source_url="https://runningcalendar.co.za/events/knysna-nite-race",source_name="RunningCalendar.co.za",
    alt_sources=["https://www.racespace.co.za/race/7237-kmc-nite-race"],
    notes="Festive-season evening race by Knysna Marathon Club; 5 km fun run/walk R65, 10 km R125. Entries via Entry Ninja.")
add(title="Monties Cycles MTB & Trail Run Challenge (incl. 6 km fun walk/run)",category="funrun",start_date="2026-12-26",time="Registration 05:00-06:30",town="Mossel Bay",
    venue="Misty Valley Farm (Laminin Agora venue)",venue_address="Erf 151, Outeniquabosch, Brandwacht, Hartenbos",price_from="R70",ticket_url="https://www.entryninja.com/events/83037",
    source_url="https://www.entryninja.com/events/83037",source_name="Entry Ninja",
    alt_sources=["https://startingline.co.za/events/monties-cycles-mtb-trail-run-challenge-a466e7dc"],
    notes="Post-Christmas family outing: 6 km fun walk/run (R70), 12 km trail run, MTB and gravel routes; deli, gin tasting and kids' play area.")
add(title="Sabrina Love Summer Challenge 2026 (beach walk & more)",category="funrun",start_date="2026-12-27",end_date="2026-12-30",time="From 08:00 on 27 Dec",town="Plettenberg Bay",
    venue="Central Beach & Kurland Estate",venue_address="Central Beach, Plettenberg Bay; Kurland Estate, The Crags",price_from="R150",
    ticket_url="https://www.entryninja.com/events/83457",
    source_url="https://www.plett-tourism.co.za/events/sabrina-love-summer-challenge-2026/",source_name="Plett Tourism",
    alt_sources=["https://startingline.co.za/events/sabrina-love-foundation-beach-walk-surf-ski-challenge-48df92f5",
                 "https://www.entryninja.com/events/83457","https://www.entryninja.com/events/83458",
                 "https://www.entryninja.com/events/83460","https://www.entryninja.com/events/83461"],
    notes="Family challenge raising funds for children in need. Entry Ninja lists: 27 Dec, Central Beach, from 08:00 — 4 km beach walk and 12 km surfski; 28 Dec, Central Beach, from 08:00 — Vitality Run 10 km and 5 km; 29 Dec, Kurland Estate, from 07:00 — MTB 40 km, 25 km and 10 km; 30 Dec, Kurland Estate, from 06:30 — trail run 21 km, 12 km and 6 km, plus a kids of steel run/swim.")
add(title="Groot Brak Grabadoo 2026 (MTB & 4.8 km fun walk)",category="funrun",start_date="2026-12-31",time="07:00-14:00",town="Groot Brak",
    venue="Groot Brak sport fields",venue_address="67 Long Street, Great Brak River",price_from="",ticket_url="",
    source_url=MB+"groot-brak-grabadoo-2026/",source_name="Visit Mossel Bay (tourism calendar)",
    notes="Iconic New Year's Eve cycling & walking event: four MTB routes or a scenic 4.8 km fun walk, plus a family fun day.")
add(title="Plett Games 2026",category="festival",start_date="2026-10-17",time="10:00-17:00",town="Plettenberg Bay",
    venue="Greenwood Bay College",venue_address="",price_from="R30",ticket_url="",
    source_url="https://www.plett-tourism.co.za/events/plett-games/",source_name="Plett Tourism",
    notes="Family-friendly team challenge festival with live music by the Bitou River Band, beer garden and kids' areas.")

# ---------------- Hope Church (Hope Family) George (added 6 Oct 2026) ----------------
HOPE="https://hopefamily.org/event/"
HOPE_VEN=dict(town="George",venue="Hope Church (Hope Family)",venue_address="Cnr Knysna Road & Fourth Street, Eastern Extension, George")
add(title="Hope Family Christmas Show",category="community",start_date="2026-12-06",time="",price_from="",ticket_url="https://www.quicket.co.za/events/409338-christmas-show-2026/#tickets",source_url=HOPE,source_name="Hope Family / Hope Church George (official site)",
    alt_sources=["https://www.quicket.co.za/events/409338-christmas-show-2026/"],
    notes="Hope Church George's annual Christmas Show (Sunday). Tickets are now on Quicket. Time not published on the church page or the ticket listing (the Quicket start is date-only).",**HOPE_VEN)
add(title="Hope Family New Year's Eve Event",category="community",start_date="2026-12-31",time="22:30",price_from="",ticket_url="https://www.quicket.co.za/events/410652-new-years-eve-event-2026/",source_url=HOPE,source_name="Hope Family / Hope Church George (official site)",
    alt_sources=["https://www.quicket.co.za/events/410652-new-years-eve-event-2026/"],
    notes="New Year's Eve gathering at Hope Church George. Tickets/registration on Quicket (listed from 22:30 on 31 Dec).",**HOPE_VEN)
add(title="Hope Youth Summer Camp (Grade 7-12)",category="community",start_date="2027-01-06",end_date="2027-01-09",time="",price_from="",ticket_url="https://www.quicket.co.za/events/401813-summer-camp-2027/#tickets",source_url=HOPE,source_name="Hope Family / Hope Church George (official site)",
    alt_sources=["https://www.quicket.co.za/events/401813-summer-camp-2027/"],
    notes="Summer camp for high-school youth (Grade 7-12) run by Hope Family George. Tickets are now on Quicket. The listing is at Nelson Mandela University (George Campus).",**HOPE_VEN)
add(title="Hope Family Night Run 2027 (10 km forest run, 5 km & 3 km fun run/walk)",category="funrun",start_date="2027-01-22",time="18:30 (expected)",town="George",
    venue="Nelson Mandela University George Campus (expected)",venue_address="Madiba Rd, George",price_from="",ticket_url="",source_url=HOPE,source_name="Hope Family / Hope Church George (official site)",
    alt_sources=["https://runningcalendar.co.za/events/hope-church-night-trail-run","https://hopefamily.org/night-run/"],
    notes="Hope Church George's annual family night run. The church's events page lists Friday 22 January 2027. Venue and 18:30 start are RunningCalendar's estimate from the 2026 edition (NMU George; 10 km forest run with torches, 5 km fun forest run/walk, 3 km road run/walk for prams and small kids; food stalls, music, medals). Not yet confirmed.",
    lat=-33.960929,lng=22.534765,geo_source="event page")

# ---- club runs with a short social distance (RunningCalendar, verified listings) ----
RC="RunningCalendar.co.za"
add(title="Oujaarsdraffie New Year's Eve run (10 km & 4 km)",category="funrun",start_date="2026-12-31",time="06:00",town="Hartenbos",venue="ATKV Amphitheatre",venue_address="Hartenbos",
    price_from="R65 (4 km)",ticket_url="https://entrytickets.net/oujaars",source_url="https://runningcalendar.co.za/events/oujaarsdraffie",source_name=RC,
    alt_sources=["https://visitmosselbay.co.za/event/oujaars-draffie/","https://entrytickets.net/oujaars"],
    notes="New Year's Eve morning 'draffie' (jog) in Hartenbos with a 4 km option alongside the 10 km, hosted by Hartenbos Drawwers. Visit Mossel Bay lists the same event (Kaap De Goede Hoop Street) with entries at entrytickets.net/oujaars.",
    lat=-34.122212,lng=22.117421,geo_source="event page")
add(title="Love Life Run, Wilderness (10 km & 5 km)",category="funrun",start_date="2026-11-04",time="18:00",town="Wilderness",venue="The Wilderness Common",venue_address="Wilderness",
    price_from="R40 (5 km)",ticket_url="",source_url="https://runningcalendar.co.za/events/love-life-run",source_name=RC,
    notes="Wednesday-evening community run in Wilderness with a 5 km option (R40). Listing verified by RunningCalendar; online entries open.",
    lat=-33.994418,lng=22.601261,geo_source="event page")
add(title="Moordkuil Race, Friemersheim (15 km & 4 km)",category="funrun",start_date="2026-12-19",time="06:30",town="Groot Brak",venue="Friemersheim Church",venue_address="Friemersheim (above Groot Brak River)",
    price_from="R35 (4 km)",ticket_url="",source_url="https://runningcalendar.co.za/events/moordkuil-race",source_name=RC,
    notes="Rural country-road race from Friemersheim church with a short 4 km option (R35). Listing verified by RunningCalendar.",
    lat=-33.952228,lng=22.143106,geo_source="event page")

# ---------------- Fancourt / Kingswood / George trail runs (added 6 Oct 2026) ----------------
add(title="Wild Mongoo Fashion Show (ladies' charity evening)",category="community",start_date="2026-12-02",time="18:30 for 19:00",town="George",venue="Fancourt",
    venue_address="Montagu St, Blanco, George",price_from="R350",ticket_url="https://www.quicket.co.za/events/397238-wild-mongoo-fashion-show/",
    source_url="https://www.quicket.co.za/events/397238-wild-mongoo-fashion-show/",source_name="Quicket",
    notes="Ladies' night at Fancourt with live entertainment by local singer Shaza, welcome drinks, goodie bags and a fashion show (Wild Mongoo apparel & Sam's Clothing). 100% of funds go to Wild Mongoo (anti-human-trafficking). Group discount for 10+.",
    lat=-33.9558525,lng=22.4142456,geo_source="event page",_img="https://images.quicket.co.za/0995293_0.png")
KW="https://www.estate-living.co.za/news/the-big-one-celebrating-our-community-centres-first-birthday/"
add(title="Kingswood Spring Fun Run/Walk for PDSA George",category="funrun",start_date="2026-10-10",time="08:00",town="George",venue="Kingswood Golf Estate",
    venue_address="Plattner Boulevard, George",price_from="",ticket_url="",source_url=KW,source_name="Kingswood BUZZard (Estate Living)",
    notes="First Kingswood Spring Fun Run/Walk, raising funds for PDSA George. Dress in spring colours/florals (best-dressed prize); kids welcome, one dog on a leash per person. Announced in the estate's homeowners' newsletter, so check with Kingswood whether non-residents can join.")
add(title="Kingswood Carols by Candlelight with Carpe Musicam",category="concert",start_date="2026-12-04",time="",town="George",venue="Kingswood Golf Estate (lawn in front of the Community Centre)",
    venue_address="Plattner Boulevard, George",price_from="",ticket_url="",source_url=KW,source_name="Kingswood BUZZard (Estate Living)",
    notes="Picnic-blanket carols evening with Carpe Musicam leading the singing. Announced in the estate's homeowners' newsletter, so check with Kingswood whether non-residents can attend.")
GT="GoTrail (trail running calendar)"
add(title="Montagu Pass Run (17 km, 10 km & 5 km trail)",category="funrun",start_date="2026-10-24",time="",town="George",venue="Herold (Montagu Pass)",venue_address="Herold, Montagu Pass, George",
    price_from="R80",ticket_url="",source_url="https://gotrail.run/en/event/montagu-pass-run",source_name=GT,alt_sources=["https://runningcalendar.co.za/races/city/george"],
    notes="Trail run on the historic Montagu Pass above George, with a 5 km option alongside the 10 km and 17 km. Entry from R80 (RunningCalendar). Map pin approximate.")
add(title="Run The Farm, Herold Wines (12-hour 5 km-loop challenge + 5 km fun run/walk)",category="funrun",start_date="2026-11-07",time="",town="George",venue="Herold Wines",venue_address="Herold, Montagu Pass, George",
    price_from="",ticket_url="",source_url="https://gotrail.run/en/event/run-the-farm-herold",source_name=GT,
    notes="12-hour trail endurance event on a 5 km mountain loop (individuals and teams of 2 or 4), plus a 5 km fun run/walk. Natural pool, vendor stalls and space for gazebos.")
add(title="Bergplaas Challenge (15-70 km MTB & 7-10 km trail)",category="funrun",
    start_date="2027-02-27",time="Registration 06:00-08:00; first start 07:30",town="Hoekwil",
    venue="Libertas Guest Farm",venue_address="Seven Passes Road, Hoekwil",
    price_from="R150 (7 km trail)",ticket_url="https://www.entryninja.com/events/83076",
    source_url="https://www.entryninja.com/events/83076",source_name="Entry Ninja",
    alt_sources=["https://chaingangevents.co.za/event/bergplaas-challenge/"],
    notes="MTB and trail event at Libertas Guest Farm, Hoekwil: 15 / 30 / 40 / 70 km MTB and 7 km (R150) and 10 km (R200) trail. Registration 06:00-08:00; 70 km starts 07:30, trail runs 08:30. CSA-sanctioned; a temp day licence is needed without a current CSA membership. Online entries have closed (Entry Ninja, checked 22 Nov 2026). GoTrail still shows the old 28 Nov 2026 date; there is no separate November event.",
    lat=-33.963133,lng=22.696628,geo_source="venue site")
add(title="Trail Girl Wilderness (2-day women's trail running tour)",category="funrun",start_date="2026-11-20",end_date="2026-11-22",time="Registration Fri 17:00",town="Wilderness",
    venue="Fairy Knowe Hotel",venue_address="Dumbleton Road, Wilderness",price_from="R5,800 pp sharing (incl. 2 nights & meals)",ticket_url="",
    source_url="https://trailgirl.co.za/tr-3-3-2/",source_name="Trail Girl (official site)",
    notes="Non-race trail running tour: day 1 15 km, day 2 16 km on SANParks/CapeNature trails, plus a sunset beach walk and Touw River canoeing. Limited to 50 entries; entries via Entry Ninja.")
add(title="Red Men Trail Run, Herold Wine Farm (18 km, 12 km & 5 km fun run)",category="funrun",start_date="2027-01-03",time="07:00 (5 km fun run 07:15)",town="George",venue="Herold Wines",venue_address="Herold, Montagu Pass, George",
    price_from="R120 (5 km)",ticket_url="",source_url="https://startingline.co.za/events/red-men-trail-run-2027-sun-3-jan-2027-george-municipality-western-cape-b44c4c0d",source_name="Starting Line",
    alt_sources=["https://gotrail.run/en/event/red-men-trail-run"],
    notes="Morning trail run in the Outeniqua Mountains followed by a picnic and wine tasting. 5 km fun run R120 (medal); 12 km and 18 km R450 (incl. custom-label Herold wine). Limited to 200 entries; picnic meals bookable.")

# ---------------- George Herald What's On diary (added 6 Oct 2026) ----------------
GH="https://www.georgeherald.com/Whatson"; GHN="George Herald (What's On)"
add(title="Grootbrak Leeskring: Morné Malan in conversation with Gerda Taljaard (Die grafdigter)",category="arts",start_date="2026-10-08",time="09:15 for 10:00",town="Groot Brak",
    venue="NG Kerk Groot-Brakrivier (church hall)",venue_address="Groot-Brakrivier",price_from="R100 members / R120 non-members",ticket_url="",source_url=GH,source_name=GHN,
    notes="Book club talk (Afrikaans): author Gerda Taljaard on her book Die grafdigter. Coffee and tea included. Enquiries: Etty Bosman 083 501 0845.",_img=HER["img"]["Grootbrak Leeskring"])
_o=HER["occ"]["Midbrak-mark"]
add(title="Midbrak-mark (Saturday market)",category="market",start_date=_o[0],end_date=_o[-1],occurrences=_o,recurrence="Every Saturday, 09:00-13:00",time="09:00-13:00",town="Groot Brak",
    venue="OpiSpoor Pub & Grill",venue_address="Groot-Brakrivier station",price_from="",ticket_url="",source_url=GH,source_name=GHN,
    notes="Weekly Saturday market at OpiSpoor Pub & Grill by the Great Brak River station.",_img=HER["img"]["Midbrak-mark"])
_o=HER["occ"]["Brinkleys-mark"]
add(title="Brinkleys-mark (Saturday market)",category="market",start_date=_o[0],end_date=_o[-1],occurrences=_o,recurrence="Every Saturday, 09:00-14:00",time="09:00-14:00",town="Klein Brak",
    venue="Brinkleys River Village",venue_address="Klein-Brakrivier",price_from="",ticket_url="",source_url=GH,source_name=GHN,
    notes="40+ stalls with fresh produce, handmade items, food and coffee every Saturday.",_img=HER["img"]["Brinkleys-mark"])
_o=HER["occ"]["Show Ground Sunday"]
add(title="Show Ground Sunday (market)",category="market",start_date=_o[0],end_date=_o[-1],occurrences=_o,recurrence="Every 2nd Sunday, 09:00-14:00",time="09:00-14:00",town="George",
    venue="George Show Ground",venue_address="R102 Airport Road, George",price_from="Free entry",ticket_url="",source_url=GH,source_name=GHN,
    notes="Local stalls, food and family fun; kids and dogs welcome. Fortnightly on Sundays (dates as listed in the Herald diary). Info: Etienne 061 044 1993.",_img=HER["img"]["Show Ground Sunday"])
add(title="Mossel Bay Mayor's Breakfast (October) with Dr Ivan Meyer",category="community",start_date="2026-10-15",time="08:30-11:00",town="Mossel Bay",
    venue="Mossel Bay Golf Club",venue_address="Mossel Bay Golf Club, Mossel Bay",price_from="",ticket_url="",source_url=GH,source_name=GHN,
    notes="Monthly mayoral breakfast; guest speaker is Western Cape Minister of Agriculture, Economic Development and Tourism Dr Ivan Meyer. Bookings: Aydn Parrott 079 149 4703 (WhatsApp) or mayoroffice@mosselbay.gov.za.",_img=HER["img"]["Oktober-burgemeestersontbyt"])
add(title="Posboom Philatelic Society 60th anniversary inter-club stamp exhibition",category="arts",start_date="2026-10-16",time="Public viewing 14:00-16:00",town="Mossel Bay",
    venue="Granary Hall, Bartolomeu Dias Museum",venue_address="Bartolomeu Dias Museum Complex, Market Street, Mossel Bay",price_from="Free",ticket_url="",source_url=GH,source_name=GHN,
    notes="Stamp clubs from Mossel Bay, George and Stilbaai meet (10:00-12:30); the exhibits are open to the public free of charge from 14:00 to 16:00.",_img=HER["img"]["Posboom-filatelistevereniging interklubbyeenkoms"])
add(title="Klein Karoo Dust 4 Glory Challenge (family obstacle & trail event)",category="funrun",start_date="2026-10-17",time="06:00",town="Oudtshoorn",
    venue="Wilgewandel Holiday Farm",venue_address="Wilgewandel Holiday Farm, Schoemanshoek, Oudtshoorn",price_from="",ticket_url="",source_url=GH,source_name=GHN,
    notes="Fitness challenge with a choice of distances, trail running routes and safe obstacle courses for kids and families; on-site catering. Entries via Entry Ninja (limited).",_img=HER["img"]["Join the Klein Karoo Dust 4 Glory Challenge at Wilgewandel!"])
add(title="Espectáculo: Marlise's School of Spanish Dance",category="arts",start_date="2026-10-17",time="18:30",town="George",
    venue="Market Community Theatre",venue_address="Market Community Theatre, George",price_from="R150",ticket_url="https://www.webtickets.co.za/v2/event.aspx?itemid=1598588884",
    source_url="https://www.webtickets.co.za/v2/event.aspx?itemid=1598588884",source_name="Webtickets",alt_sources=[GH],
    notes="An evening of colourful Spanish (flamenco) dance by Marlise's School of Spanish Dance.",lat=-33.9777839,lng=22.495311,geo_source="event page")
# Skipped: "Motion Art Academy: In The Beginning" (Herald lists 17 Oct 2026, but its poster reads 17-18 October 2025 with 2025 weekdays and
# the Herald ran the same item in Oct 2025, so it looks like a recycled listing; no 2026 confirmation found).
add(title="Oppi Pot: comedy with Johnnie Campher",category="arts",start_date="2026-10-18",time="18:00",town="Mossel Bay",
    venue="Mossel Bay Town Hall",venue_address="Marsh Street, Mossel Bay",price_from="",ticket_url="",source_url=GH,source_name=GHN,
    notes="Comedian Johnnie Campher's new show. Tickets on Webtickets or at Pick n Pay stores. Enquiries: 082 375 1910.",_img=HER["img"]["Oppi Pot with Johnnie Campher"])
add(title="Schalk Bezuidenhout: Hey Hey Divorcé (stand-up comedy)",category="arts",start_date="2026-10-21",end_date="2026-10-23",time="19:00",town="George",
    venue="George Arts Theatre",venue_address="125 York Street, George",price_from="R250",ticket_url="https://www.quicket.co.za/events/375531-hey-hey-divorc-21-23-october/",
    source_url="https://www.quicket.co.za/events/375531-hey-hey-divorc-21-23-october/",source_name="Quicket",alt_sources=[GH],
    notes="Raw, real stand-up about divorce. No under-16s.",lat=-33.9560661,lng=22.4579849,geo_source="event page",_img="https://images.quicket.co.za/0921787_0.jpeg")
add(title="Schalk Bezuidenhout: Hey Hey Divorcé at Fancourt (stand-up comedy)",category="arts",start_date="2026-10-19",time="19:00-21:00",town="George",
    venue="The Ballroom at Fancourt",venue_address="Montagu St, Blanco, George",price_from="",ticket_url="https://www.quicket.co.za/events/398647-schalk-bezuidenhout/",
    source_url="https://www.quicket.co.za/events/398647-schalk-bezuidenhout/",source_name="Quicket",alt_sources=["https://www.quicket.co.za/events/398017-hey-hey-divorc/","https://fancourt.co.za/events1/schalk-bezuidenhout/"],
    notes="An evening of comedy with a little Fancourt flair: Schalk brings Hey Hey Divorcé to the Fancourt Ballroom.",lat=-33.9558525,lng=22.4142456,geo_source="event page",_img="https://images.quicket.co.za/0991309_0.jpeg")
add(title="Herbertsdale Oktoberfees",category="festival",start_date="2026-10-24",time="From 09:00",town="Herbertsdale",
    venue="Athlone Plaas",venue_address="Athlone farm, Herbertsdale",price_from="",ticket_url="",source_url=GH,source_name=GHN,
    notes="NG Kerk Herbertsdale's annual October fete on Athlone farm: local meat, vegetables and fruit, potjies, puddings and roosterkoek. Enquiries: Jan Labuschagne 082 555 1466.",_img=HER["img"]["Herbertsdale Oktoberfees"])
add(title="Eerste vir Alles: Frank Opperman & Margit Meyer-Rödenbeck (Afrikaans comedy play)",category="arts",start_date="2026-10-24",end_date="2026-10-25",time="19:00",town="George",
    venue="George Arts Theatre",venue_address="125 York Street, George",price_from="R250",ticket_url="https://www.webtickets.co.za/v2/event.aspx?itemid=1601879662",
    source_url="https://www.webtickets.co.za/v2/event.aspx?itemid=1601879662",source_name="Webtickets",alt_sources=[GH],
    notes="Romantic comedy play: two of SA's best storytellers play the original 'power couple' in a classic case of he said, she said.",lat=-33.9560661,lng=22.457985,geo_source="event page",_img=HER["img"]["Eerste vir alles met Frank Opperman en Margit Meyer-Rödenbeck"])

# ---- NSRI (National Sea Rescue Institute) fundraiser runs ----
add(title="Stilbaai NSRI 10 km & 6 km Fun Run (New Year's Eve)",category="funrun",start_date="2026-12-31",time="07:00",town="Still Bay",
    venue="NSRI Station 31, Main Road",venue_address="Main Rd, Still Bay West, Still Bay, 6674",price_from="R100",
    ticket_url="https://www.entryninja.com/events/84625",
    source_url="https://www.entryninja.com/events/84625",source_name="Entry Ninja",
    alt_sources=["https://runningcalendar.co.za/events/stilbaai-10km/2026","https://racepass.com/za/races/stillbaai-10km"],
    notes="Annual New Year's Eve run in aid of NSRI Stilbaai: 10 km race and 6 km fun run/walk, start and finish at NSRI Station 31. The route runs along the Goukou River, the sea and dunes. Entries on Entry Ninja from R100; the 6 km is listed there as a 5 km class with a 6 km distance.",
    lat=-34.3868037,lng=21.4261681,geo_source="event page")

# ---- restaurant listings (approved by Christopher, 6 Oct 2026) ----
import datetime as _dt
def _weekly(wds,start="2026-10-06",end=None):
    end=end or HORIZON
    d=_dt.date.fromisoformat(start);e=_dt.date.fromisoformat(end);out=[]
    while d<=e:
        if d.weekday() in wds: out.append(d.isoformat())
        d+=_dt.timedelta(days=1)
    return out
add(title="Vinyl Krispies: Bassline Society rooftop vinyl session at Pili Pili",category="concert",start_date="2026-11-28",time="12:00-21:00",town="Sedgefield",
    venue="Pili Pili Sedgefield (rooftop)",venue_address="2 Claude Urban Drive, Myoli Beach, Sedgefield",price_from="R100",ticket_url="",
    source_url="https://www.toodoo.co.za/vinyl-krispies-sedgefield/",source_name="toodoo.co.za",
    notes="Afternoon of house music and vinyl culture on the Pili Pili rooftop: classic records (vinyl only), cold drinks and ocean views. Entry R100.",lat=-34.0348895,lng=22.8068601,geo_source="nominatim")
_tw=_weekly({2,4})
add(title="Live entertainment at Tapas & Oysters (Wednesday & Friday evenings)",category="concert",start_date=_tw[0],end_date=_tw[-1],occurrences=_tw,
    recurrence="Every Wednesday and Friday evening",time="Evenings",town="Knysna",venue="Tapas & Oysters, Thesen Island",venue_address="TH 29, Thesen Island, Knysna",
    price_from="",ticket_url="",source_url="https://tapasknysna.co.za/contact/",source_name="Tapas & Oysters (official site)",
    notes="The restaurant advertises live entertainment on Wednesday and Friday evenings. No artists or start times are listed; dates here are the weekly pattern within the window, so check with the restaurant (044 382 7196) before going.",
    lat=-34.048978,lng=23.048194,geo_source="event page")
_hn=_weekly({1});_hq=_weekly({3},end="2026-10-29")
add(title="Noot vir Noot music quiz night at Hennie's George (Tuesdays)",category="quiz",start_date=_hn[0],end_date=_hn[-1],occurrences=_hn,
    recurrence="Every Tuesday, 19:00",time="19:00",town="George",venue="Hennie's George",venue_address="42 York Street, George",
    price_from="",ticket_url="",source_url="https://www.therealhennies.co.za/branches/hennies-george",source_name="Hennie's George (official branch page)",
    notes="Afrikaans music quiz night in the style of the TV show; prizes to be won, free entry (first come, first served). Hennie's October and November 2026 What's On posters say 'Every Tuesday 19:00'; dates after November follow that weekly pattern and are not yet confirmed. Enquiries: 062 579 8350.",alt_sources=["https://www.therealhennies.co.za/img/posters/whatson-nov-2026/george.jpg"],_img="https://www.therealhennies.co.za/img/posters/whatson-nov-2026/george.jpg",
    lat=-33.9658718,lng=22.4512367,geo_source="nominatim")
add(title="Quiz Night at Hennie's George (Thursdays)",category="quiz",start_date=_hq[0],end_date=_hq[-1],occurrences=_hq,
    recurrence="Every Thursday, 19:00 (until October 2026)",time="19:00",town="George",venue="Hennie's George",venue_address="42 York Street, George",
    price_from="",ticket_url="",source_url="https://www.therealhennies.co.za/branches/hennies-george",source_name="Hennie's George (official branch page)",
    notes="Pub quiz night; prizes to be won, free entry (first come, first served). Hennie's October 2026 What's On poster said 'Every Thursday 19:00'; the November 2026 poster moves quiz night to Tuesdays (see the Tuesday listing). Enquiries: 062 579 8350.",alt_sources=["https://www.therealhennies.co.za/img/posters/whatson-oct-2026/george.jpg"],_img="https://www.therealhennies.co.za/img/posters/whatson-oct-2026/george.jpg",
    lat=-33.9658718,lng=22.4512367,geo_source="nominatim")

for _t,_d,_tm in [("John Masser live at Hennie's George","2026-10-17","18:00"),("Landman live at Hennie's George","2026-10-30","19:00")]:
    add(title=_t,category="concert",start_date=_d,time=_tm,town="George",venue="Hennie's George",venue_address="42 York Street, George",
        price_from="Free",ticket_url="",source_url="https://www.therealhennies.co.za/img/posters/whatson-oct-2026/george.jpg",source_name="Hennie's George (October 2026 What's On poster)",
        alt_sources=["https://www.therealhennies.co.za/branches/hennies-george"],
        notes="Live music at Hennie's George. Free entry, first come, first served (per the branch's October 2026 What's On poster).",
        lat=-33.9658718,lng=22.4512367,geo_source="nominatim",_img="https://www.therealhennies.co.za/img/posters/whatson-oct-2026/george.jpg")
_hk=_weekly({2})
add(title="Donkiekar Boere Orkes live at Hoeka Toeka Pub & Diner (Wednesdays)",category="concert",start_date=_hk[0],end_date=_hk[-1],occurrences=_hk,
    recurrence="Every Wednesday, 18:00-21:00",time="18:00-21:00",town="Hoekwil",venue="Hoeka Toeka Pub & Diner",venue_address="48 Church Road, Hoekwil",
    price_from="",ticket_url="",source_url="https://www.foodyas.com/ZA/Hoekwil/837657939628374/Hoeka-Toeka-Pub-%26-Diner",source_name="Hoeka Toeka Pub & Diner (Facebook posts, via Foodyas)",
    notes="Boere-orkes night with the Donkiekar Boere Orkes, fire and comfort food. The pub's Facebook posts (Aug-Sep 2026) say 'every Wednesday from 6 to 9'; later dates follow that pattern and aren't individually confirmed. Bookings essential: 079 917 2222.")

# ---- Quiz nights (added 2026-10-06) ----
def _nth(wd,nths,start="2026-10-06",end=None):
    end=end or HORIZON
    """dates in window that are the n-th (1..5) or last (-1) given weekday of their month"""
    out=[]
    for d in _weekly({wd},start,end):
        x=_dt.date.fromisoformat(d); n=(x.day-1)//7+1; last=(x+_dt.timedelta(days=7)).month!=x.month
        if n in nths or (-1 in nths and last): out.append(d)
    return out
_HP="https://www.therealhennies.co.za/img/posters/whatson-nov-2026/%s.jpg"
_HPO="https://www.therealhennies.co.za/img/posters/whatson-oct-2026/%s.jpg"
_HB="https://www.therealhennies.co.za/branches/hennies-%s"
for _slug,_town,_name,_addr,_wd,_wdn,_ph,_price,_ll in [
    ("hartenbos","Hartenbos","Hennie's Hartenbos","156 Paardekraal Avenue, Hartenbos, Mossel Bay",2,"Wednesday","044 868 0677","Free",None),
    ("oudtshoorn","Oudtshoorn","Hennie's Oudtshoorn","114 Baron van Rheede Street, Oudtshoorn",3,"Thursday","078 884 7268","Free",None),
    ("durbanville","Cape Town","Hennie's Durbanville","7B Pampoenkraal Lane, Durbanville, Cape Town",1,"Tuesday","066 374 5732","Free",(-33.8327892,18.6479816,"nominatim (street)")),
    ("brackenfell","Cape Town","Hennie's Brackenfell","Shop 57, Brackenfell Shopping Centre, Old Paarl Road, Brackenfell, Cape Town",1,"Tuesday","068 924 7654","R30",(-33.8674704,18.7062255,"nominatim (street, approximate)")),
    ]:
    _d=_weekly({_wd})
    _free="free entry, first come, first served" if _price=="Free" else "tickets R30"
    _pm,_post=("October",_HPO%_slug) if _slug=="hartenbos" else ("November",_HP%_slug)
    add(title="Quiz Night at %s (%ss)"%(_name,_wdn),category="quiz",start_date=_d[0],end_date=_d[-1],occurrences=_d,
        recurrence="Every %s, 19:00"%_wdn,time="19:00",town=_town,venue=_name,venue_address=_addr,price_from=_price,ticket_url="",
        source_url=_HB%_slug,source_name="%s (official branch page)"%_name,alt_sources=[_post],_img=_post,
        notes="Pub quiz night with prizes to be won; %s. The branch's %s 2026 What's On poster says 'Every %s 19:00' and the branch page lists the next quiz; dates after %s follow that weekly pattern and are not yet confirmed. Enquiries: %s."%(_free,_pm,_wdn,_pm,_ph),
        **({"lat":_ll[0],"lng":_ll[1],"geo_source":_ll[2]} if _ll else {}))
_GRT="https://www.knysna.n2rs.com/knysna-diary-october.html"
_GRN=("Garden Route Trivia League team quiz run by Craft Quiz Nights: suitable for all ages, teams of 4 to 6 ideal (no minimum or maximum), prizes sponsored by the venue and Craft Quiz Nights. "
      "Listed in the Knysna Diary for October 2026 as '%s'; later dates follow that pattern and aren't individually confirmed. No start time published; contact 082 335 9406.")
for _t,_town,_ven,_addr,_dl,_rec,_ll in [
    ("Garden Route Trivia League quiz at Goose Valley Golf Club (Tuesdays)","Plettenberg Bay","Goose Valley Golf Club","Goose Valley Golf Club, Plettenberg Bay",_weekly({1}),"Tuesdays",None),
    ("Garden Route Trivia League quiz at Red Bridge Brewing Co. (1st Wednesday)","Knysna","Red Bridge Brewing Co.","Noble Street, Knysna Industria, Knysna",_nth(2,{1}),"1st Wednesday",(-34.04692,23.0772008,"nominatim")),
    ("Garden Route Trivia League quiz at Knysna Distillery (2nd-5th Wednesdays)","Knysna","Knysna Distillery","5 Uil Street, Knysna Industria, Knysna",_nth(2,{2,3,4,5}),"2nd, 3rd, 4th (+5th) Wednesdays",(-34.0448812,23.0727766,"nominatim")),
    ("Garden Route Trivia League quiz at Rocket, George (Thursdays)","George","Rocket","Arbour Road, Heatherlands, George",_weekly({3}),"Thursdays",(-33.946309,22.456057,"nominatim")),
    ]:
    add(title=_t,category="quiz",start_date=_dl[0],end_date=_dl[-1],occurrences=_dl,recurrence=_rec,time="",town=_town,venue=_ven,venue_address=_addr,
        price_from="",ticket_url="",source_url=_GRT,source_name="Knysna Diary (n2rs.com), October 2026",notes=_GRN%_rec,
        **({"lat":_ll[0],"lng":_ll[1],"geo_source":_ll[2]} if _ll else {}))
_bq=_nth(3,{-1})
add(title="Quiz Night at The Backyard Beer Garden (last Thursday of the month)",category="quiz",start_date=_bq[0],end_date=_bq[-1],occurrences=_bq,
    recurrence="Last Thursday of every month, 19:00-21:00",time="19:00-21:00",town="Jeffreys Bay",venue="The Backyard Beer Garden",venue_address="12 Oosterland Street, Jeffreys Bay",
    price_from="",ticket_url="",source_url="https://9ty9.co.za/events/quiz-night-a-the-backyard-2026-09-24/",source_name="9ty9.co.za (Jeffreys Bay what's on)",
    alt_sources=["https://9ty9.co.za/events/quiz-night-a-the-backyard-2026-08-27/"],
    notes="Monthly quiz night hosted by Brian C. Pyle, every last Thursday. Listings exist for 27 Aug and 24 Sep 2026; the dates here follow that monthly pattern and aren't individually confirmed.",
    lat=-34.051257,lng=24.921325,geo_source="nominatim (street)")

# ---- Festive dining: Christmas 2026 (added 2026-10-06). Only 2026-dated offers with a price, menu or booking page. ----
add(title="Christmas Day Lunch at Moody Lagoon, Benguela Cove",category="festive",start_date="2026-12-25",time="12:00",town="Hermanus",venue="Moody Lagoon restaurant, Benguela Cove Lagoon Wine Estate",
    venue_address="Benguela Cove Lagoon Wine Estate, Walker Bay, Hermanus",price_from="",ticket_url="https://benguelacove.co.za/products/christmas-lunch-2026",
    source_url="https://benguelacove.co.za/products/christmas-lunch-2026",source_name="Benguela Cove (official site)",
    notes="Multi-course Christmas lunch from 12:00: camembert milk-bun wreath to share; choice of honey-glazed gammon, stuffed chicken or smoked roast beef with sides; Amarula malva pudding or summer trifle. Kids' menu available. Christmas brunch 09:30-11:30 also offered. Price per person not published on the page; a 50% deposit secures the booking. Menu: on the booking page (downloadable). Bookings: 087 357 0637, info@benguelacove.co.za.",
    lat=-34.3459946,lng=19.1346456,geo_source="nominatim")
_LB="https://www.lagoonbeachhotel.co.za/dining/events/"
add(title="Christmas Day Lunch buffet at Lagoon Beach Hotel",category="festive",start_date="2026-12-25",time="12:00",town="Cape Town",venue="Lagoon Beach Hotel & Spa",
    venue_address="1 Lagoon Gate Drive, Milnerton, Cape Town",price_from="R850 pp",ticket_url=_LB+"christmas-day-lunch-a-spectacular-festive-feast",
    source_url=_LB+"christmas-day-lunch-a-spectacular-festive-feast",source_name="Lagoon Beach Hotel (official site)",
    notes="Christmas buffet with sushi station, turkey, sirloin, pork belly, linefish and dessert buffet; live entertainment, welcome drink, crackers and a festive gift. R850 per person; children under 12 half price, under 5 free. Full pre-payment required. Menu: on the event page. Bookings: events@lagoonbeachhotel.co.za, 021 528 2000.",
    lat=-33.8922946,lng=18.4826759,geo_source="nominatim")
add(title="Frugal & Festive Christmas Day buffet at Lagoon Beach Hotel",category="festive",start_date="2026-12-25",time="",town="Cape Town",venue="Lagoon Beach Hotel & Spa",
    venue_address="1 Lagoon Gate Drive, Milnerton, Cape Town",price_from="R500 pp",ticket_url=_LB+"frugal-festive-an-affordable-christmas-day-lunch-buffet",
    source_url=_LB+"frugal-festive-an-affordable-christmas-day-lunch-buffet",source_name="Lagoon Beach Hotel (official site)",
    notes="Lighter, budget Christmas Day lunch buffet: roast turkey, gammon, linefish, Christmas pudding, mince pies, sherry trifle. R500 per person including a welcome drink. Menu: on the event page. Bookings: events@lagoonbeachhotel.co.za, 021 528 2000.",
    lat=-33.8922946,lng=18.4826759,geo_source="nominatim")
_CG="https://www.capegrace.com/experiences/festive-season/"
for _t,_d,_tm,_p,_n in [
    ("Christmas Eve Dinner at Heirloom, Cape Grace","2026-12-24","18:30-20:00 (seatings)","R2,500 pp","Welcome drink and live pianist, festive starters table, choice of three mains and family-style desserts. R2,500 per person. Seatings from 18:30, final seating 20:00. Smart casual."),
    ("Christmas Day Lunch at Heirloom, Cape Grace","2026-12-25","12:00-15:00","R3,000 pp","Festive lunch with a classical live trio, overlooking the V&A Waterfront marina. R3,000 per person excluding beverages; under-12s may choose the festive or junior à la carte menu. Smart casual."),
    ("Christmas Day Dinner at Heirloom, Cape Grace","2026-12-25","18:30-21:30","R2,500 pp","Festive dinner with live pianist. R2,500 per person excluding beverages. Smart casual."),
    ]:
    add(title=_t,category="festive",start_date=_d,time=_tm,town="Cape Town",venue="Heirloom Restaurant, Cape Grace",venue_address="West Quay Road, V&A Waterfront, Cape Town",
        price_from=_p,ticket_url=_CG,source_url=_CG,source_name="Cape Grace (official site)",notes=_n+" Bookings: capegrace.reservations@fairmont.com.",
        lat=-33.9087013,lng=18.4204936,geo_source="nominatim")
add(title="Christmas Day Lunch at Quentin at Oakhurst, Hout Bay",category="festive",start_date="2026-12-25",time="12:30",town="Cape Town",venue="Quentin at Oakhurst",
    venue_address="Oakhurst Farm, Main Road, Hout Bay",price_from="R2,239 pp",ticket_url="https://oakhurstbarn.com/menu/christmas-day-lunch/",
    source_url="https://oakhurstbarn.com/menu/christmas-day-lunch/",source_name="Quentin at Oakhurst (official site)",
    notes="Published 'Christmas Menu 2026': Brut with gravadlax blinis, vichyssoise with Kalahari truffle, Cape seafood salad, goose liver terrine, buchu sorbet, roast duck with apricot and pecan stuffing, Christmas pudding and mince pies. R2,239 per person, under-12s R395 (price published by 26 Oct 2026). Seating 12:30. The restaurant is open for lunch only on 25 December. Bookings: 021 790 4888, bookings@oakhurstbarn.com.",
    lat=-34.0205556,lng=18.3747623,geo_source="nominatim (suburb)")

# ---- New Year's Eve 2026 (added 2026-10-06); real categories kept, the app tags them via the 'nye' flag ----
add(title="Great Gatsby New Year's Eve party at Benguela Cove",category="concert",start_date="2026-12-31",end_date="2027-01-01",time="19:30-01:00",town="Hermanus",
    venue="Benguela Cove Lagoon Wine Estate",venue_address="Benguela Cove Lagoon Wine Estate, Walker Bay, Hermanus",price_from="R850 pp",
    ticket_url="https://benguelacove.co.za/products/new-years-eve-2026",source_url="https://benguelacove.co.za/products/new-years-eve-2026",source_name="Benguela Cove (official site)",
    notes="Roaring Twenties NYE party by the Bot River Lagoon: live DJ, 360-degree video booth, midnight countdown; Gatsby / black-tie dress. Standard ticket R850 pp early bird (until 15 Nov), R950 after; with picnic basket R1,350 / R1,450; under-12 R450. Capped at 180 guests. Dinner at Moody Lagoon restaurant can be booked separately.",
    lat=-34.3459946,lng=19.1346456,geo_source="nominatim")
add(title="New Year's Eve White Marina Soirée at Cape Grace",category="festive",start_date="2026-12-31",end_date="2027-01-01",time="18:30-01:00",town="Cape Town",
    venue="Heirloom Restaurant, Cape Grace",venue_address="West Quay Road, V&A Waterfront, Cape Town",price_from="R6,500 pp",
    ticket_url="https://www.capegrace.com/experiences/festive-season/",source_url="https://www.capegrace.com/experiences/festive-season/",source_name="Cape Grace (official site)",
    notes="Canapés and Blanc de Blanc in the Library Lounge, dinner in Heirloom, dessert on the Pool Deck, live music. R6,500 per person, R3,500 under 12. Yacht-chic dress encouraged. Bookings: capegrace.reservations@fairmont.com.",
    lat=-33.9087013,lng=18.4204936,geo_source="nominatim")
add(title="New Year's Eve at Bascule Bar, Cape Grace",category="concert",start_date="2026-12-31",end_date="2027-01-01",time="12:00-02:00",town="Cape Town",
    venue="Bascule Bar, Cape Grace",venue_address="West Quay Road, V&A Waterfront, Cape Town",price_from="",
    ticket_url="",source_url="https://www.capegrace.com/experiences/festive-season/",source_name="Cape Grace (official site)",
    notes="Waterfront NYE at Bascule with a live jazz band, DJ, cocktails and the bar menu. Tables first come, first served (no reservations); no children. No entry price published.",
    lat=-33.9087013,lng=18.4204936,geo_source="nominatim")
add(title="New Year's Eve dinner at The Commodore Hotel (V&A Waterfront)",category="festive",start_date="2026-12-31",end_date="2027-01-01",time="19:30-02:00",town="Cape Town",
    venue="The Commodore Hotel",venue_address="Portswood Road, V&A Waterfront, Cape Town",price_from="R1,395 pp",
    ticket_url="https://www.legacyhotels.co.za/commodore-hotel/new-year-2026",source_url="https://www.legacyhotels.co.za/commodore-hotel/new-year-2026",source_name="The Commodore Hotel (Legacy Hotels)",
    notes="International buffet with live cooking stations and live entertainment; midnight toast on the terrace with views of the Waterfront fireworks. R1,395 per adult. Bookings essential: commodore@legacyhotels.com, 021 415 1000.",
    lat=-33.9050499,lng=18.4183932,geo_source="nominatim (street)")
add(title="MonteVista Community New Year's Eve Dinner Dance",category="community",start_date="2026-12-31",end_date="2027-01-01",time="19:00-01:00",town="Cape Town",
    venue="Edgemead Hall",venue_address="100 Edgemead Drive, Edgemead, Cape Town",price_from="R450 pp",
    ticket_url="https://www.quicket.co.za/events/390561-montevista-community-new-years-eve-dinner-dance/",source_url="https://www.quicket.co.za/events/390561-montevista-community-new-years-eve-dinner-dance/",source_name="Quicket",
    alt_sources=["https://www.findmy.co.za/entertainment/events_details/montevista-community-new-years-eve-dinner-dance/63411"],
    notes="Community dinner dance with live band 'Just Like That', lamb on the spit and braaied chicken; bring your own drinks. R450 pp early bird (to 30 Nov), R495 after; bookings close 18 Dec. Proceeds go to neighbourhood security cameras.",
    lat=-33.8802452,lng=18.5424385,geo_source="event page",_img="https://images.quicket.co.za/0977885_0.jpeg")
add(title="New Year's Fireworks 80's Lumo Party Cruise",category="concert",start_date="2026-12-31",end_date="2027-01-01",time="22:00-01:15",town="Cape Town",
    venue="Cape Town Cruises, V&A Waterfront",venue_address="Shop 8, Quay 5, V&A Waterfront, Cape Town",price_from="R1500",
    ticket_url="https://www.quicket.co.za/events/383158-new-years-fireworks-80s-lumo-party-cruise/",source_url="https://www.quicket.co.za/events/383158-new-years-fireworks-80s-lumo-party-cruise/",source_name="Quicket",
    notes="Three-hour 80s neon party cruise along the Cape Town coastline: boarding 22:00, departure 22:15, back 01:15; shared charcuterie boards and a bottle of bubbly per couple, fireworks at midnight. Listing says R1,899 per person; Quicket shows tickets from R1,500. Info: 066 428 9676.",
    lat=-33.9061852,lng=18.4209652,geo_source="event page",_img="https://images.quicket.co.za/0942732_0.jpeg")

# ---- Nature & outdoors / community groups (added 2026-10-06) ----
_BLP="BirdLife Plettenberg Bay (official site)"
add(title="BirdLife Plett talk & dinner: Chanel Visser – Seabirds in Need: Rescue, Research and Recovery",category="nature",start_date="2026-10-12",
    time="17:45 arrival, 18:00 talk, 19:30 dinner",town="Plettenberg Bay",venue="Plettenberg Bay Country Club",venue_address="Piesang Valley Road, Plettenberg Bay",
    price_from="R50",ticket_url="https://birdlife-plett.co.za/event/dinner-presentation-talk-chanel-visser-seabirds-in-need/",
    source_url="https://birdlife-plett.co.za/event/dinner-presentation-talk-chanel-visser-seabirds-in-need/",source_name=_BLP,
    notes="CapeNature marine ranger Chanel Visser, coordinator of the Plett Marine Stranding Network, on seabird strandings along the Garden Route: which species strand and why, how to tell a resting bird from one in distress, and how to respond safely. Talk and dinner R200 members / R220 non-members (dinner bookings close Thu 8 Oct); talk only R50 members / R60 non-members. Bookings via Quicket only (link on the club's event page); enquiries Jenny Wilson 083 388 5006. Cash bar.",
    lat=-34.0651111,lng=23.3505023,geo_source="nominatim",_img="https://birdlife-plett.co.za/wp-content/uploads/2026/02/ChannelSeabirdTalkPoster-845x321.jpeg")
add(title="BirdLife Plett birding walk (October)",category="nature",start_date="2026-10-17",time="07:30-11:00",town="Plettenberg Bay",
    venue="Venue to be confirmed",venue_address="Plettenberg Bay area",price_from="",ticket_url="",
    source_url="https://birdlife-plett.co.za/event/birding-walk-october-venue-to-be-confirmed/",source_name=_BLP,
    notes="Monthly morning birding walk by BirdLife Plettenberg Bay. The venue is still to be confirmed on the club's event page; contact info@birdlife-plett.co.za or 082 878 6662 to join. The club notes that Garden Route weather can force last-minute changes.",
    lat=-34.052778,lng=23.369444,geo_source="town centroid (venue to be confirmed)",_img="https://birdlife-plett.co.za/wp-content/uploads/2025/03/IMG_1835-845x321.jpg")
add(title="BirdLife Plett Feather Chase & year-end braai",category="nature",start_date="2026-11-14",time="07:00-14:00",town="Plettenberg Bay",
    venue="Venue to be confirmed",venue_address="Plettenberg Bay area",price_from="",ticket_url="",
    source_url="https://birdlife-plett.co.za/event/feather-chase-and-year-end-braai-2026/",source_name=_BLP,
    notes="The club's annual Feather Chase (a morning of birding to tick as many species as possible) followed by the year-end braai. Venue still to be confirmed on the club's event page; contact info@birdlife-plett.co.za or 082 878 6662.",
    lat=-34.052778,lng=23.369444,geo_source="town centroid (venue to be confirmed)",_img="https://birdlife-plett.co.za/wp-content/uploads/2025/12/PHOTO-2025-11-21-14-59-05-845x321.jpg")
add(title="Great Southern Bioblitz 2026 – Garden Route (iNaturalist citizen science)",category="nature",start_date="2026-11-27",end_date="2026-11-30",
    time="All day; Wild Rescue iNaturalist workshops Sat 28 & Sun 29 Nov",town="Still Bay",venue="Anywhere in the Garden Route; workshops at Wild Rescue nature reserve",
    venue_address="Wild Rescue nature reserve, Stilbaai (Hessequa)",price_from="Free",ticket_url="https://www.inaturalist.org/projects/great-southern-bioblitz-2026-garden-route",
    source_url="https://www.knysnaplettherald.com/News/Article/Local-News/wild-rescue-nature-reserve-champions-the-great-southern-bioblitz-2026-for-garden-route-district-202609211200",
    source_name="Knysna-Plett Herald",alt_sources=["https://wildrescue.co.za/wild-rescue-nature-reserve-champions-the-great-southern-bioblitz-2026-for-garden-route-district/","https://www.inaturalist.org/projects/great-southern-bioblitz-2026-garden-route","https://www.knysna.n2rs.com/knysna-diary-november.html"],
    notes="Four-day Southern Hemisphere biodiversity survey: photograph any wild plant, animal or fungus and upload it to the free iNaturalist app, linked to the 'Great Southern Bioblitz 2026 - Garden Route' project. Free, no expertise needed; 14 days afterwards to finish uploads and IDs. Wild Rescue (Garden Route organiser) runs practical iNaturalist workshops and trail walks at its reserve on 28 and 29 November; times and bookings to be announced on its social media.",
    lat=-34.368333,lng=21.411111,geo_source="town centroid (reserve near Stilbaai)",_img="https://wildrescue.co.za/wp_2023/wp-content/uploads/2026/09/GSBB-2026-Garden-Route-1024x429.png")
add(title="Garden Route Indigenous Plant Fair",category="market",start_date="2026-10-30",end_date="2026-11-01",time="",town="George",
    venue="Garden Route Botanical Garden",venue_address="",price_from="",ticket_url="",
    source_url="https://www.knysna.n2rs.com/knysna-diary-october.html",source_name="Knysna Diary (n2rs.com), October 2026",
    alt_sources=["https://botanicalgarden.org.za/","https://www.facebook.com/GRBotanical/"],
    notes="Annual plant fair (the garden says it is usually on the first weekend of November): 5,000+ indigenous plants of 400+ species for sale, gardening talks and indigenous-focused presentations, creative art workshops, food and craft stalls and a kids zone. Times not yet published; Garden Route Botanical Garden 044 874 1558.",
    lat=-33.9442967,lng=22.4627937,geo_source="nominatim",_img="https://botanicalgarden.org.za/wp-content/uploads/2022/03/GBGC-Front-Page.jpg")
add(title="Art & Flowers exhibition for Hospice Knysna Sedgefield",category="community",start_date="2026-10-27",end_date="2026-10-28",
    time="Tue 13:00-17:00; Wed 09:30-15:00",town="Knysna",venue="Amble Ridge",venue_address="Sunninghill Drive, Hunters Home, Knysna",price_from="",ticket_url="",
    source_url="https://www.hospiceknysna.org.za/news-and-events/up-and-coming-events/",source_name="Hospice Knysna Sedgefield (official site)",
    notes="Hospice fundraiser: floral art interpretations of local paintings, with selected paintings on sale. Hospice 044 384 0593.",
    lat=-34.0518308,lng=23.0785323,geo_source="nominatim (suburb)",_img="https://www.hospiceknysna.org.za/wp-content/uploads/2021/11/feature_events.jpg")
_SS="https://www.iloveboobies.co.za/pages/2026-secret-swim"
for _t,_ll in (("Sedgefield",(-34.015606,22.802768)),("Plettenberg Bay",(-34.052778,23.369444))):
    add(title=f"ILoveBoobies Secret Swim 2026 – {_t}",category="community",start_date="2026-10-10",time="Gather 07:30, briefing 08:00",town=_t,
        venue="Secret beach location (pin sent at 21:00 the night before)",venue_address=_t,price_from="R200",
        ticket_url="https://www.iloveboobies.co.za/products/secret-swim-2026-choose-your-location",source_url=_SS,source_name="ILoveBoobies ZA NPC (official site)",
        alt_sources=["https://www.knysna.n2rs.com/knysna-diary-october.html"],
        notes="Women-only, phone-free 90-minute sea dip (not a race) honouring breast-cancer fighters, survivors and those lost; female lifesavers at every venue. R200 donation funds free breast screenings in underserved communities. Register online; the exact spot is emailed and messaged at 21:00 on 9 October. Bring a plate or snacks to share afterwards.",
        lat=_ll[0],lng=_ll[1],geo_source="town centroid (exact spot kept secret)",_img="https://www.iloveboobies.co.za/cdn/shop/files/Blue_pink_horizontal_911750e1-2f9a-4f40-91db-b5748e83bd6b_1200x1200.jpg?v=1777311214")
add(title="George Festival 2026 (sport, culture & music)",category="festival",start_date="2026-12-12",end_date="2026-12-16",time="",town="George",
    venue="Various venues across George",venue_address="George",price_from="",ticket_url="",
    source_url="https://www.george.gov.za/planning-development/local-economic-development/tourism/george-festival-2025-culture-sport-art/",source_name="George Municipality",
    alt_sources=["https://www.george.gov.za/george-festival-2026-set-to-be-bigger-and-better/","https://www.georgeherald.com/News/Article/Local-News/george-festival-2026-expands-with-more-sport-beach-activities-and-entertainment-202608260841"],
    notes="Second George Festival, 12-16 December 2026: 10s rugby, soccer, athletics, vlakkie cricket, beach volleyball, table tennis, netball, disability sport, a 10 km road race, and gospel and jazz music festivals. Programme, venues and times still to be announced. In 2025 the municipality's Annual Lights Festival (Christmas lights switch-on at Unity Park, York Street) opened the festival; the 2026 lights date is not yet published.",
    lat=-33.963,lng=22.4617,geo_source="town centroid (multiple venues)",_img="https://cms.groupeditors.com/img/2026/Aug/7ef5396d-7ede-4bad-9787-f398172de717.JPG")

# ---- Christmas 2026 (carols / Christmas concerts) ----
add(title="Die Heilige Nag – Petronel Baard & Mathys Roets Christmas concert",category="concert",start_date="2026-12-21",time="19:00-21:00",town="Hartenbos",
    venue="NG Gemeente Hartenbos",venue_address="4 Majuba Avenue, Hartenbos",price_from="R200",
    ticket_url="https://www.quicket.co.za/events/392041-die-heilige-nag/",source_url="https://www.quicket.co.za/events/392041-die-heilige-nag/",source_name="Quicket",
    notes="One-night Christmas show: Petronel Baard and her orchestra with singer Mathys Roets, Christmas favourites on violin, percussion, guitars, cello and piano, plus Christmas stories. Tickets from R200 via Quicket or the church office 044 695 0440; WhatsApp Petronel 082 737 8416.",
    lat=-34.1227323,lng=22.1178284,geo_source="nominatim (street)",_img="https://images.quicket.co.za/0989377_0.jpeg")
add(title="Christmas Eve Carols by Candlelight & buffet at St Francis Links",category="festive",start_date="2026-12-24",time="18:00-21:00",town="St Francis Bay",
    venue="St Francis Links Clubhouse",venue_address="1 Jack Nicklaus Drive, St Francis Links, St Francis Bay",price_from="R295",
    ticket_url="https://www.quicket.co.za/events/392121-christmas-eve-buffet/",source_url="https://www.quicket.co.za/events/392121-christmas-eve-buffet/",source_name="Quicket",
    alt_sources=["https://9ty9.co.za/events/christmas-eve-buffet/","https://www.findmy.co.za/entertainment/events_details/christmas-eve-buffet/62204"],
    notes="Carols by Candlelight from 18:00, then a Christmas Eve buffet with live entertainment by Nádine from 19:00. Kids can decorate gingerbread houses and reindeer cookies; parents can drop off gifts for Santa to hand out. From R295.",
    lat=-34.1620331,lng=24.8150387,geo_source="event page",_img="https://images.quicket.co.za/0970950_0.jpeg")

# ---- Running Guy races merge (added 2026-10-06): missing fun runs / marathons / trails from the 6 Oct 2026–28 Feb 2027 export ----
RG_SRC="Running Guy races dashboard"
add(title="Sleeping Beauty Race, Riversdale (10 km & 5 km)",category="funrun",start_date="2026-10-10",town="Riversdale",venue="Riversdale Town Square",venue_address="Riversdale Town Square, Riversdale",price_from="",ticket_url="https://entrytickets.net/sleepingbeautyrace/enter",source_url="https://entrytickets.net/sleepingbeautyrace/enter",source_name="EntryTickets",notes="Small-town road 10/5 km from Riversdale Town Square, 07:00 start. About 1h45 west of George; same day as Meiringspoort Half. Online entries open on EntryTickets (10 km R115, 5 km R60; temp licence R50); close 7 Oct. Price hint from Running Guy (unverified): R115, 5; R60; R50 — confirm on the entry page. Listed by Running Guy (Garden Route races dashboard).",alt_sources=["https://dash.streblainnovations.com/races/"])
add(title="Fancourt Marathon (42.2 km & 21.1 km)",category="funrun",start_date="2026-10-17",town="George",venue="The Ridge at Fancourt",venue_address="Fancourt, George",price_from="",ticket_url="https://www.entryninja.com/events/83786-fancourt-marathon",source_url="https://www.entryninja.com/events/83786-fancourt-marathon",source_name="Entry Ninja",notes="Home-soil marathon from The Ridge at Fancourt. Mix of tar, dirt tracks and farm roads — gravel shoes optional. Entries close 10 Oct. Excellent local A-race. Price hint from Running Guy (unverified): R350 — confirm on the entry page. Optional paid race t-shirts (Half/Full Marathon editions) available via Entry Ninja shop at R350 — not included with entry. Medals included. Listed by Running Guy (Garden Route races dashboard).",lat=-33.9679097,lng=22.4106706,geo_source="nominatim",alt_sources=["https://dash.streblainnovations.com/races/"],_img="https://d1zwi51l39apzt.cloudfront.net/uploads/events/83786/NRRm87oZGnkCGskwX81D2ADqon88KhBO8CZwKOqG.jpg")
add(title="George Used Car Parts 10 km Race (10 km & 5 km)",category="funrun",start_date="2026-11-07",town="George",venue="George",venue_address="George",price_from="",ticket_url="",source_url="https://runningcalendar.co.za/races/city/george",source_name="RunningCalendar.co.za",notes="Local Saturday 10/5 km. Same day as Winelands if staying home. Listed by Running Guy (Garden Route races dashboard).",alt_sources=["https://dash.streblainnovations.com/races/"])
add(title="Vlakte Marathon (Heidelberg to Witsand; 42.2 / 21.1 / 10.4 / 5 km)",category="funrun",start_date="2026-11-20",end_date="2026-11-21",town="Witsand",venue="Heidelberg to Witsand Beach",venue_address="Heidelberg / Witsand, Western Cape",price_from="",ticket_url="",source_url="https://runningcalendar.co.za/events/vlakte-marathon/2026",source_name="RunningCalendar.co.za",notes="Point-to-point from Heidelberg to Witsand Beach. Comrades/Two Oceans qualifier. Entries via EntryNinja close 16 Nov. ~1.5h west of George. Price hint from Running Guy (unverified): R255; R150 — confirm on the entry page. T-shirt R255 and socks R150 listed as paid add-ons on RunningCalendar. Listed by Running Guy (Garden Route races dashboard).",lat=-34.394444,lng=20.846111,geo_source="nominatim (finish town)",alt_sources=["https://dash.streblainnovations.com/races/"])
add(title="Palm Tyres Half Marathon (21.1 / 10 / 5 km)",category="funrun",start_date="2026-12-05",time="06:00 (10 km 06:10, 5 km 06:15)",town="George",venue="Palm Tyres, 68 Courtenay Street",venue_address="Palm Tyres, 68 Courtenay Street, Camfers Drift, George",price_from="R65",ticket_url="https://aswd.co.za/etn/palm-tyres-half-marathon/",source_url="https://runningcalendar.co.za/events/palm-tyres-half-marathon",source_name="RunningCalendar.co.za",notes="Outeniqua Harriers 30th-anniversary road race from Palm Tyres: 21.1 km at 06:00, 10 km at 06:10 and 5 km fun run at 06:15. Online entries are open on the ASWD page (tickets from R65, plus a R15 online fee) and close on Wednesday 2 December 2026; pre-entries at Top Gear Sport (Meade Street), Loerie Centre (Ters) and MountCo (Courtenay Street) until 17:00 that day. Limited late entries on race day. ASWD lists the venue as Palm Tyre, top of York Street (Courtenay Street / Camfers Drift).",lat=-33.955153,lng=22.460659,geo_source="event page",alt_sources=["https://aswd.co.za/etn/palm-tyres-half-marathon/","https://allevents.in/george/palm-tyres-marathon/200031084582925","https://dash.streblainnovations.com/races/"])
add(title="Somerson Half Marathon, Hartenbos (21.1 / 10 / 5 km)",category="funrun",start_date="2026-12-12",town="Hartenbos",venue="Hartenbos",venue_address="Hartenbos",price_from="",ticket_url="",source_url="https://runningcalendar.co.za/races/city/george",source_name="RunningCalendar.co.za",notes="Hartenbos half in the December holiday cluster. Local, flat-ish coastal roads. Listed by Running Guy (Garden Route races dashboard).",alt_sources=["https://dash.streblainnovations.com/races/"])
add(title="Louis Massyn Rocket Run (10 km & 5 km)",category="funrun",start_date="2026-12-14",time="18:00 (5 km 18:10)",town="George",venue="Rocket, 27 Arbour Road",venue_address="Rocket, 27 Arbour Road, Heatherlands, George",price_from="R65",ticket_url="https://aswd.co.za/etn/louis-massyn-rocket-10km-run/",source_url="https://runningcalendar.co.za/events/louis-massyn-rocket-run",source_name="RunningCalendar.co.za",notes="Outeniqua Harriers evening road race at Rocket: 10 km at 18:00 (R125, temp licence R50 for unlicensed runners) and 5 km fun run at 18:10 (R65). Online entries on the ASWD page close 10 December 2026 or when sold out; pre-entries at Top Gear Sport (Meade Street), Loerie Centre (Ters) and MountCo (Courtenay Street) until 17:00 that day. Late entries 14:00–17:30 on race day (extra R20).",lat=-33.946309,lng=22.456057,geo_source="nominatim",alt_sources=["https://aswd.co.za/etn/louis-massyn-rocket-10km-run/","https://runningcalendar.co.za/organisers/outeniqua-harriers","https://dash.streblainnovations.com/races/"])
add(title="Fancourt 10 km",category="funrun",start_date="2026-12-18",town="George",venue="Fancourt",venue_address="Fancourt, George",price_from="",ticket_url="",source_url="https://runningcalendar.co.za/races/city/george",source_name="RunningCalendar.co.za",notes="Estate 10 km at Fancourt. Fast, scenic, local. Listed by Running Guy (Garden Route races dashboard).",lat=-33.9679097,lng=22.4106706,geo_source="nominatim",alt_sources=["https://dash.streblainnovations.com/races/"],_img="https://d1zwi51l39apzt.cloudfront.net/uploads/events/83786/NRRm87oZGnkCGskwX81D2ADqon88KhBO8CZwKOqG.jpg")
add(title="Lappiesbaai 10 km on the Beach (10 km & 5 km)",category="funrun",start_date="2026-12-24",time="08:00",town="Still Bay",
    venue="Lappiesbaai Beach, Stilbaai East",venue_address="Main Road East, Lappies Baai, Gordon St, Still Bay East",price_from="R100",
    ticket_url="https://www.entryninja.com/events/84724",
    source_url="https://www.entryninja.com/events/84724",source_name="Entry Ninja",
    alt_sources=["https://runningcalendar.co.za/events/lappiesbaai-10km/2026","https://dash.streblainnovations.com/races/"],
    notes="Confirmed on Entry Ninja for 24 Dec 2026: 5 km and 10 km out-and-back beach run, start and finish on the main swimming beach at Lappiesbaai, Stilbaai East. Start 08:00.",
    lat=-34.3731358,lng=21.4287405,geo_source="event page")
add(title="Tower-2-Sea Trail Run (56 / 50 / 42 / 33 km)",category="funrun",start_date="2026-12-20",town="Knysna",venue="Buffelsnek Fire Tower → Thesen Island",venue_address="Buffelsnek / Thesen Island, Knysna",price_from="",ticket_url="https://entrytickets.co.za/tower2sea",source_url="https://www.wannado.co.za/t2s",source_name="WannaDo / Tower-2-Sea (official site)",notes="Sunrise start at Buffelsnek Fire Tower, descend through Knysna Forest (Outeniqua Hiking Trail / elephant paths) to Thesen Island. Distances 33–56 km (no short fun-run option). Listed by Running Guy (Garden Route races dashboard).",lat=-34.0477753,lng=23.0537836,geo_source="nominatim (finish)",alt_sources=["https://entrytickets.co.za/tower2sea","https://dash.streblainnovations.com/races/"],_img="https://static.wixstatic.com/media/b877ad_7f3f771780fb4c59a5b86f2d957ac913~mv2.jpg")
add(title="Chasing Cheese Burgers (10 km & 5 km)",category="funrun",start_date="2027-01-13",town="George",venue="George",venue_address="George",price_from="",ticket_url="",source_url="https://runningcalendar.co.za/races/city/george",source_name="RunningCalendar.co.za",notes="Date is provisional (Running Guy estimate — often from the prior year); confirm before travelling. Quirky local midweek 10/5 km. Confirm closer to January. George city calendar lists Wed 13 Jan 2027 as date TBC. Listed by Running Guy (Garden Route races dashboard).",alt_sources=["https://dash.streblainnovations.com/races/"])
add(title="Two Lagoons (30 km & 10 km)",category="funrun",start_date="2027-01-30",town="Hoekwil",venue="Hoekwil / Wilderness lakes",venue_address="Hoekwil",price_from="",ticket_url="",source_url="https://runningcalendar.co.za/events/two-lagoons/2026",source_name="RunningCalendar.co.za",notes="Date is provisional (Running Guy estimate — often from the prior year); confirm before travelling. Point-to-point / lake-country roads between Wilderness lakes. Organised by Cape Multisport Eden. Beautiful local long run. 2026 edition was 31 Jan at Libertas Guest Farm, Hoekwil (30/10 km). George calendar lists Sat 30 Jan 2027 — not yet independently verified. Listed by Running Guy (Garden Route races dashboard).",alt_sources=["https://dash.streblainnovations.com/races/"])
add(title="De Dekke Spar Run, Great Brak (21.1 / 10 / 5 km)",category="funrun",start_date="2027-02-06",town="Groot Brak",venue="Great Brak River",venue_address="Great Brak River",price_from="",ticket_url="",source_url="https://runningcalendar.co.za/races/city/george",source_name="RunningCalendar.co.za",notes="Date is provisional (Running Guy estimate — often from the prior year); confirm before travelling. Great Brak half. Coastal village roads between Mossel Bay and George. George city calendar lists Sat 6 Feb 2027 as date TBC. Listed by Running Guy (Garden Route races dashboard).",alt_sources=["https://dash.streblainnovations.com/races/"])
add(title="Knysna Heads Marathon (42.2 / 21.1 / 10 / 5 km)",category="funrun",start_date="2027-02-13",town="Knysna",venue="Thesen Islands",venue_address="Thesen Island, Knysna",price_from="",ticket_url="",source_url="https://runningcalendar.co.za/events/knysna-heads-marathon",source_name="RunningCalendar.co.za",notes="Date is provisional (Running Guy estimate — often from the prior year); confirm before travelling. Comrades & Two Oceans qualifier around the Knysna lagoon and Heads. Flagship local marathon of February if confirmed. RunningCalendar estimates Saturday 13 Feb 2027 from prior years — not yet confirmed by Knysna Marathon Club. Listed by Running Guy (Garden Route races dashboard).",lat=-34.0477753,lng=23.0537836,geo_source="nominatim",alt_sources=["https://dash.streblainnovations.com/races/"])
add(title="Van Kervel School 10 km Night Race (10 km & 5 km)",category="funrun",start_date="2027-02-17",time="18:00",town="George",venue="Van Kervel School",venue_address="Van Kervel School, 2 Meyer Street, George",price_from="",ticket_url="",source_url="https://runningcalendar.co.za/events/van-kervel-night-race",source_name="RunningCalendar.co.za",notes="Outeniqua Harriers midweek night race at Van Kervel School, 2 Meyer Street, George: 10 km and 5 km, both starting 18:00. Date, time and venue confirmed on RunningCalendar; 2027 entry fees and an online entry link have not been published yet.",lat=-33.9581121,lng=22.4784664,geo_source="nominatim",alt_sources=["https://runningcalendar.co.za/organisers/outeniqua-harriers","https://dash.streblainnovations.com/races/"])
add(title="Outeniqua Chair Challenge (42.2 / 21.1 / 10 / 5 km)",category="funrun",start_date="2027-02-20",town="George",venue="George",venue_address="George",price_from="",ticket_url="",source_url="https://runningcalendar.co.za/events/occ-chair-challenge",source_name="RunningCalendar.co.za",notes="Date is provisional (Running Guy estimate — often from the prior year); confirm before travelling. George marathon/half from Carpe Diem School (Bos en Dal), 07:00 start. Hilly Outeniqua course; ASWD-sanctioned. RunningCalendar estimate from previous year; 2027 date not confirmed. Listed by Running Guy (Garden Route races dashboard).",alt_sources=["https://dash.streblainnovations.com/races/"])
add(title="Infantry School Cango Marathon (42.2 / 21.1 / 10 / 4 km)",category="funrun",start_date="2027-02-26",end_date="2027-02-27",town="Oudtshoorn",venue="Cango Caves / Ou Tol (finish: Military Base Oudtshoorn sports ground)",venue_address="Cango Caves, R328, Oudtshoorn",price_from="R112",ticket_url="https://topevents.co.za/event/infantry-school-cango-42-2km-21-1km-2027-2/",source_url="https://topevents.co.za/event/infantry-school-cango-42-2km-21-1km-2027-2/",source_name="Top Events",notes="2027 entries are now on Top Events. 4 km fun run/walk on Friday 26 February 2027 at 17:00 from the Military Base Oudtshoorn sports ground. Marathon starts 06:00 at the Cango Caves, half marathon 06:00 at the Ou Tol and 10 km 06:30 at Resort Africa Inn, all finishing at the Military Base sports ground (transport from the Infantry School parade ground from 04:00). Fees: 42.2 km R350 licensed / R420 unlicensed, 21.1 km R280 / R350, 10 km R112 / R182. The Top Events page dates only the fun run; the race-morning date (27 Feb) is from RunningCalendar / Running Guy.",lat=-33.3922844,lng=22.2143761,geo_source="nominatim",alt_sources=["https://runningcalendar.co.za/events/cango-marathon","https://dash.streblainnovations.com/races/"])
add(title="Meiringspoort Half Marathon (21.1 km & 12.5 km)",category="funrun",start_date="2026-10-10",town="De Rust",venue="Meiringspoort",venue_address="Meiringspoort, De Rust",price_from="",ticket_url="https://www.entryninja.com/events/83907-32nd-meiringspoort-2026",source_url="https://www.entryninja.com/events/83907-32nd-meiringspoort-2026",source_name="Entry Ninja",notes="Spectacular poort road race through the Swartberg. Day-trip from George via the Outeniqua Pass / N12. Listed by Running Guy (Garden Route races dashboard).",lat=-33.4527786,lng=22.5593648,geo_source="nominatim",alt_sources=["https://dash.streblainnovations.com/races/"])
add(title="Crusaders 21.1 km & 10 km (plus 5 km fun run/walk), Gqeberha",category="funrun",start_date="2026-10-17",town="Gqeberha",venue="Crusaders, Gqeberha",venue_address="Gqeberha",price_from="",ticket_url="https://startingline.co.za/events/crusaders-211km-10km-race-5km-fun-runwalk-cc2aecd5",source_url="https://startingline.co.za/events/crusaders-211km-10km-race-5km-fun-runwalk-cc2aecd5",source_name="Starting Line",notes="Classic PE club half and 10 km with fun run. Same weekend as Fancourt — choose George or a PE road trip. Listed by Running Guy (Garden Route races dashboard).",lat=-33.9618598,lng=25.6186731,geo_source="town centroid",alt_sources=["https://dash.streblainnovations.com/races/"])
add(title="Cape Cobra Trail Marathon (42 / 33 / 21 / 10 km)",category="funrun",start_date="2026-10-24",town="Cape Town",venue="Table Mountain / Constantia (TMNP)",venue_address="Table Mountain National Park, Cape Town",price_from="",ticket_url="https://www.capecobratrail.com/",source_url="https://www.capecobratrail.com/",source_name="Cape Cobra Trail (official site)",notes="Wild TMNP ridgelines: 42 km ~2,000 m, 33 km ~1,800 m, 21 km ~1,000 m. Technical, prestige trail marathon. Finish-line festival at Constantia Uitsig. Limited-edition technical starters tee included in every entry, plus a branded bag and collectible patch. Listed by Running Guy (Garden Route races dashboard).",lat=-33.987,lng=18.41,geo_source="town centroid (TMNP)",alt_sources=["https://dash.streblainnovations.com/races/"],_img="http://static1.squarespace.com/static/67e5bd6f1f64ea0bc9a7450e/t/6822b772e836fd0ec7c860c1/1747105650/og.jpg")
add(title="Two Views Challenge, Gqeberha (10 km & 5 km)",category="funrun",start_date="2026-10-24",town="Gqeberha",venue="Italian Social Club, Broadwood",venue_address="Broadwood, Gqeberha",price_from="",ticket_url="",source_url="https://runningcalendar.co.za/events/two-views-challenge",source_name="RunningCalendar.co.za",notes="Charlo AC 10/5 km from the Italian Social Club, Broadwood. Entries via Webtickets until 21 Oct. On-the-day entries from 05:00. Listed by Running Guy (Garden Route races dashboard).",lat=-33.9618598,lng=25.6186731,geo_source="town centroid",alt_sources=["https://dash.streblainnovations.com/races/"])
add(title="Sportsmans Warehouse Winelands Marathon (42.2 / 21.1 / 10 km)",category="funrun",start_date="2026-11-07",town="Stellenbosch",venue="Stellenbosch / Somerset West",venue_address="Stellenbosch",price_from="",ticket_url="",source_url="https://runningcalendar.co.za/events/winelands-marathon/2026",source_name="RunningCalendar.co.za",notes="47th Helderberg Harriers showpiece through Stellenbosch/Somerset West. Comrades & Two Oceans 2027 qualifier. Sold out. Entry includes a pair of Balega socks. No race t-shirt listed. Listed by Running Guy (Garden Route races dashboard).",lat=-33.934444,lng=18.869167,geo_source="nominatim",alt_sources=["https://dash.streblainnovations.com/races/"])
add(title="RMB Ultra-trail Cape Town (100 mile / 100 / 55 / 35 / 23 / 16 km)",category="funrun",start_date="2026-11-20",end_date="2026-11-22",town="Cape Town",venue="Table Mountain / Cape Peninsula",venue_address="Cape Town",price_from="",ticket_url="https://www.ultratrailcapetown.com/",source_url="https://www.ultratrailcapetown.com/",source_name="Ultra-trail Cape Town (official site)",notes="SA's premier mountain ultra festival on Table Mountain / Peninsula. 100 miler ~7,000 m+. International field. Book travel early. Clashes with Vlakte Marathon. Listed by Running Guy (Garden Route races dashboard).",lat=-33.9249,lng=18.4241,geo_source="town centroid",alt_sources=["https://dash.streblainnovations.com/races/"],_img="https://static.wixstatic.com/media/1576ea_decfb2ed86c14c9cadafa9325df39a92%7Emv2.jpg")
add(title="NMB 1City Marathon (42.2 / 21.1 / 10 / 5 km)",category="funrun",start_date="2026-12-06",town="Gqeberha",venue="Baywest Mall",venue_address="Baywest Mall, Gqeberha",price_from="",ticket_url="",source_url="https://runningcalendar.co.za/events/nmb-1-city-marathon/2026",source_name="RunningCalendar.co.za",notes="EP Athletics Comrades & Two Oceans qualifier from Baywest Mall. Marathon and half listed as free; 10/5 km R50. Entries via Webtickets. Strong PE destination race. Price hint from Running Guy (unverified): R50; r 21; r 10 — confirm on the entry page. Listed by Running Guy (Garden Route races dashboard).",lat=-33.9519318,lng=25.4606019,geo_source="nominatim",alt_sources=["https://dash.streblainnovations.com/races/"])
add(title="Central Athletics 10 km Nature Run (10 km & 5 km)",category="funrun",start_date="2026-12-20",town="Cape Town",venue="False Bay Nature Reserve (Zeekoevlei)",venue_address="Zeekoevlei, Cape Town",price_from="",ticket_url="",source_url="https://runningcalendar.co.za/events/central-athletics-nature-run",source_name="RunningCalendar.co.za",notes="False Bay Nature Reserve. Flat reserve roads. Cape Town holiday 10 km. Date/venue confirmed; fees not yet published. Listed by Running Guy (Garden Route races dashboard).",lat=-34.0620199,lng=18.508325,geo_source="nominatim",alt_sources=["https://dash.streblainnovations.com/races/"])
add(title="First Choice Race, Jeffreys Bay (15 km & 5 km fun run)",category="funrun",start_date="2027-01-09",time="06:30 (5 km 06:40)",town="Jeffreys Bay",
    venue="Victory Christian School",venue_address="Red Heart Cres, Noorsekloof, Jeffreys Bay, 6331",price_from="R40",
    ticket_url="https://www.entryninja.com/events/84834",
    source_url="https://www.entryninja.com/events/84834",source_name="Entry Ninja",
    alt_sources=["https://racepass.com/za/races/first-choice-race","https://dash.streblainnovations.com/races/"],
    notes="Confirmed on Entry Ninja for 9 Jan 2027 (the previous 2 Jan listing was a provisional estimate). 15 km from 06:30, 5 km fun run from 06:40, and a 60 m Milki Moo Dash later in the morning, at Victory Christian School. The 21.1 km and 10 km distances from earlier estimates are not on the 2027 entry listing.",
    lat=-34.027996,lng=24.9083309,geo_source="event page")
add(title="Balwin Sport Peninsula Marathon (42.2 km & 21.1 km)",category="funrun",start_date="2027-02-21",town="Cape Town",venue="Simon's Town / False Bay coastline",venue_address="Simon's Town, Cape Town",price_from="",ticket_url="",source_url="https://runningcalendar.co.za/events/cape-peninsula-marathon",source_name="RunningCalendar.co.za",notes="Date is provisional (Running Guy estimate — often from the prior year); confirm before travelling. Point-to-point along the False Bay coastline. One of SA's most scenic road marathons. Confirm official 2027 date with Celtic Harriers. Celtic Harriers / RunningCalendar list ~21 Feb 2027. Some third-party sites said 14 Feb — treat as unconfirmed late-February. Listed by Running Guy (Garden Route races dashboard).",lat=-34.193181,lng=18.433266,geo_source="nominatim",alt_sources=["https://dash.streblainnovations.com/races/"])
add(title="Hermanus Trail Run (35 / 25 / 15 km + 18 km beach)",category="funrun",start_date="2027-02-26",end_date="2027-02-28",town="Hermanus",venue="Fernkloof Nature Reserve / Walker Bay",venue_address="Fernkloof Nature Reserve, Hermanus",price_from="",ticket_url="https://energyevents.co.za/hermanus-trail-run/",source_url="https://energyevents.co.za/hermanus-trail-run/",source_name="Energy Events (official site)",notes="Energy Events: Sat Fernkloof Nature Reserve (35/25/15 km, up to 1,500 m), Sun Walker Bay 18 km beach. Compulsory kit. Whale-coast trails. ~4h from George / easy Overberg weekend. Listed by Running Guy (Garden Route races dashboard).",lat=-34.3913049,lng=19.2797882,geo_source="nominatim",alt_sources=["https://dash.streblainnovations.com/races/"],_img="https://energyevents.co.za/wp-content/uploads/2026/07/BRAND-NEW-600-x-400-px-6.png")

# ---------------- Plett venues: Barrington's, Stanley Island, Slops (added 7 Oct 2026) ----------------
BAR=dict(town="Plettenberg Bay",venue="Barrington's",venue_address="Piesang Valley Road, Plettenberg Bay",source_name="Barrington's (official site)")
add(title="Barrington's Oktoberfest 2026",category="festival",start_date="2026-10-31",time="",price_from="",ticket_url="https://account.dineplan.com/widgetframe/HFBQCc9v?date=2026-10-31",source_url="https://www.barringtonsplett.co.za/events-news/",alt_sources=["https://www.barringtonsplett.co.za/oktoberfest-25/"],notes="Second Barrington's Oktoberfest; tickets live via the venue's booking page. 2025 edition had live bands, Barrington's brews on tap and German fare.",**BAR)
add(title="Barrington's Wine Festival 2026",category="festival",start_date="2026-12-16",time="",price_from="",ticket_url="",source_url="https://www.barringtonsplett.co.za/barringtons-wine-festival-25/",alt_sources=[],notes="Save-the-date announced by Barrington's (9th edition). 2025 had 20 SA estates, 100+ wines and live jazz; tickets not yet listed.",**BAR)
add(title="New Year's Eve at Barrington's (DJ Mike)",category="restaurant",start_date="2026-12-31",time="",price_from="",ticket_url="https://calendar.dineplan.com/HFBQCc9v/guests?guests=1&date=2026-12-31",source_url="https://www.barringtonsplett.co.za/events-news/",alt_sources=[],notes="NYE party with DJ Mike and bubbly; book via Dineplan.",**BAR)
add(title="Paradisco – On The Island",category="festival",start_date="2026-12-27",time="12:00-21:00",town="Plettenberg Bay",venue="Stanley Island",venue_address="Stanley Island, Keurbooms River, Plettenberg Bay",price_from="",ticket_url="",source_url="https://allevents.in/plettenberg-bay/paradisco-on-the-island-27-december-2026/80002348646276",source_name="AllEvents (organiser: Anything Goes)",alt_sources=[],notes="Disco party on Stanley Island by Anything Goes. Tickets & tables 'coming soon'. Listing shows both 12:00 and 14:00 start.")
occ=[d for d in _dates("2026-11-01",HORIZON,[4]) if int(d[8:])<=7]
add(title="First Fridays at Slops (monthly)",category="restaurant",start_date=occ[0],end_date=occ[-1],occurrences=occ,recurrence="First Friday of every month",time="",town="Plettenberg Bay",venue="Slops Plett",venue_address="Shop 5, Melville's Centre, 9 Main Street, Plettenberg Bay",price_from="Free entry",ticket_url="",source_url="https://plettrestaurants.com/2026/03/05/slops-plett-3/",source_name="Plett Restaurants",alt_sources=["https://www.foodyas.com/ZA/Plettenberg-Bay/262885126912508/SLOPS--Plett"],notes="10% off food & drinks bill and merch, DJ all night, free kiddies margarita pizza for under-12s. Announced as every month from March 2026; later dates follow that pattern and aren't individually confirmed.")

# ---------------- Knysna December (added 7 Oct 2026) ----------------
add(title="Kevin Fraser – DECADANCE comedy tour, live in Knysna",category="musical",start_date="2026-12-12",time="Doors 18:00, show 20:00",town="Knysna",venue="34 Waenhout – Live Venue",venue_address="11 Hadeda St, Knysna Industrial, Knysna",price_from="",ticket_url="https://kevinfraserofficial.com/worlds/stage",source_url="https://34waenhout.co.za/upcoming-events/",source_name="34 Waenhout (official site)",alt_sources=["https://kevinfraserofficial.com/worlds/stage","https://allevents.in/knysna/kevin-fraser-live-in-knysna-2026/200030644166524"],notes="Stand-up comedy: 10 years of Kevin Fraser. Tickets via kevinfraserofficial.com.")
add(title="MATTHEW MOLE live in Knysna",category="concert",start_date="2026-12-22",time="15:00 (gates 13:30)",town="Knysna",venue="Blend Country Restaurant & Pub",venue_address="George Rex Dr, Knysna",price_from="R320",ticket_url="https://www.quicket.co.za/events/401549-matthew-mole-live-in-knysna/",source_url="https://www.quicket.co.za/events/401549-matthew-mole-live-in-knysna/",source_name="Quicket",alt_sources=[],notes="Phase 1 R320 until 22 Nov, Phase 2 R360, gate R400. Kids 5 and under free.")

# ---------------- George (added 7 Oct 2026) ----------------
add(title="Cula presents David vs Goliath – Ultimate Wine Battle (Cederberg vs De Grendel)",category="restaurant",start_date="2026-10-14",time="",town="George",venue="Cula Restaurant & Bar",venue_address="Shop 22, Outeniqua Village, Saint George's Rd, George",price_from="R695",ticket_url="https://cula.co.za/reservations/",source_url="https://www.cula.co.za/",source_name="Cula (official site, specials poster)",alt_sources=[],notes="Wine pairing evening with David Nieuwoudt (Cederberg) and Charles Hopkins (De Grendel). R695 pp. Book: 044 630 0701 / reservations@cula.co.za. Start time not published.")

# ---------------- Wilderness: Beach House (added 7 Oct 2026) ----------------
BH=dict(town="Wilderness",venue="Beach House Bar & Kitchen (Wilderness Beach House Backpackers)",venue_address="Sands Road, Leentjiesklip, Wilderness",price_from="Free entry",ticket_url="",source_name="Wilderness Beach House (official site)")
occ=_dates("2026-10-11",HORIZON,{SUN})
add(title="Sunday Sessions – live music at Beach House Wilderness",category="concert",start_date=occ[0],end_date=occ[-1],occurrences=occ,recurrence="Every Sunday, 15:00-18:00",time="15:00-18:00",source_url="https://wildernessbeachhouse.com/live-music/",alt_sources=["https://www.toodoo.co.za/sunday-sessions-live-music/"],notes="Local and touring acts on the ocean-view deck, wood-fired pizza. Walk-in only (no table bookings). Weekly series; individual acts for upcoming dates not yet announced.",**BH)
occ=_dates("2026-10-08",HORIZON,{3})
add(title="Open Mic Night at Beach House Wilderness (Thursdays)",category="concert",start_date=occ[0],end_date=occ[-1],occurrences=occ,recurrence="Every Thursday, 18:00-22:00",time="18:00-22:00",source_url="https://wildernessbeachhouse.com/bar-kitchen/",alt_sources=["https://wildernessbeachhouse.com/"],notes="Run with One Two Sound Solutions; sign up at the bar from 18:00, house PA and amps available.",**BH)

# ---------------- Venue sweep 7 Oct 2026: new Quicket listings (Garden Route) ----------------
QU="https://www.quicket.co.za/events/"
BB=dict(town="Mossel Bay",venue="The Beach Bar",venue_address="26 Beach East Boulevard, Die Voor Bay, Mossel Bay",source_name="Quicket",alt_sources=[])
add(title="REAL NICE presents HIGH TIDE (KLINX)",category="concert",start_date="2026-12-04",time="18:00-00:00",price_from="R80",ticket_url=QU+"401475-real-nice-presents-high-tide/",source_url=QU+"401475-real-nice-presents-high-tide/",notes="House/Afro house DJ night opening the REAL NICE summer. 18+, cashless.",**BB)
add(title="REAL NICE presents DAY DREAMING",category="concert",start_date="2026-12-11",time="18:00-00:00",price_from="R80",ticket_url=QU+"401479-real-nice-presents-day-dreaming/",source_url=QU+"401479-real-nice-presents-day-dreaming/",notes="Warm-up party with REAL NICE resident DJs. 18+.",**BB)
add(title="REAL NICE presents MOSSEL-BIZA (SICKLUV)",category="festival",start_date="2026-12-12",time="14:00-00:00",price_from="R120",ticket_url=QU+"401482-real-nice-presents-mossel-biza/",source_url=QU+"401482-real-nice-presents-mossel-biza/",notes="Main REAL NICE summer event: 2 dancefloors, 6 DJs. 18+.",**BB)
add(title="Groove Ritual & Friends – Outdoor Edition",category="concert",start_date="2026-11-08",time="13:00",town="Mossel Bay",venue="Tau Lifestyle Cafe (TLC)",venue_address="Crotz Road, Asla, Mossel Bay",price_from="R60",ticket_url=QU+"400787-groove-ritual-and-friendsoutdoor-edition/",source_url=QU+"400787-groove-ritual-and-friendsoutdoor-edition/",source_name="Quicket",alt_sources=[],notes="Outdoor DJ day (DJ Ermy headlining). Pre-sale R60, gate R80. Denim & white theme.")
add(title="Vinyl Krispies – Bassline Society rooftop session",category="concert",start_date="2026-11-28",time="12:00-21:00",town="Sedgefield",venue="Pili Pili Sedgefield",venue_address="2 Claude Urban Drive, Myoli Beach, Sedgefield",price_from="R100",ticket_url=QU+"400823-vinyl-krispies-pili-pili-sedgefield/",source_url=QU+"400823-vinyl-krispies-pili-pili-sedgefield/",source_name="Quicket",alt_sources=[],notes="Vinyl house music on the Pili Pili rooftop. Pre-sold tickets only, no door sales.")
add(title="Andrew Young Picnic Concert",category="concert",start_date="2027-01-17",time="15:30",town="Wilderness",venue="Fairy Knowe Hotel",venue_address="1 Dumbleton Road, Wilderness",price_from="",ticket_url=QU+"399052-andrew-young-picnic-concert/",source_url=QU+"399052-andrew-young-picnic-concert/",source_name="Quicket",alt_sources=[],notes="Saxophonist Andrew Young in the hotel gardens; bring a picnic.")

# ---------------- GTR (Garden Route Trail Running) weekly runs + padel/paddling (added 7 Oct 2026) ----------------
GTR="https://gtrtrails.run/gtr-runs/"
occ=_dates("2026-10-12",HORIZON,[0])
add(title="GTR Monday Social Trail Run (~8 km)",category="funrun",start_date=occ[0],end_date=occ[-1],occurrences=occ,recurrence="Every Monday, 17:40",time="17:40",town="George",venue="Garden Route Trail Running (route varies)",venue_address="George (route posted on GTR WhatsApp group before 12:00 on the day)",price_from="",ticket_url="",source_url=GTR+"monday-social-runs/",source_name="GTR (official site)",alt_sources=["https://www.strava.com/clubs/GTRtrails"],notes="Social group trail run, ~8 km circular, 1-2 h; nobody left behind. Route & start announced on the GTR WhatsApp group. Dogs on leash. No cost published.",club_only=True)
occ=_dates("2026-10-08",HORIZON,[3])
add(title="GTR Thursday Time Trial (5 km / 3 km trail)",category="funrun",start_date=occ[0],end_date=occ[-1],occurrences=occ,recurrence="Every Thursday, runners 17:30 / walkers 17:15",time="17:30 (walkers 17:15)",town="George",venue="Camphersdrift Road (in the dip)",venue_address="Camphersdrift Road, George",price_from="",ticket_url="",source_url=GTR+"thursday-gtr-time-trial/",source_name="GTR (official site)",alt_sources=["https://www.strava.com/clubs/GTRtrails"],notes="Weekly time trial, rain or shine. Join the GTR Strava club; first-timers get a number via 081 366 4394. Site also lists a 5 km Garden Route Dam route. Dogs on leash; kids under 12 accompanied. No cost published.",club_only=True)
occ=_dates("2026-10-13",HORIZON,[1])
add(title="GTR Tuesday Time Trial Mossel Bay (5 km / 3 km)",category="funrun",start_date=occ[0],end_date=occ[-1],occurrences=occ,recurrence="Every Tuesday, runners 17:30 / walkers 17:15",time="17:30 (walkers 17:15)",town="Mossel Bay",venue="Mossel Bay Sports Ground (Bruns Street entrance)",venue_address="Bruns Street, Mossel Bay",price_from="",ticket_url="",source_url="https://www.strava.com/clubs/GTRtrails",source_name="GTR club page on Strava (official)",alt_sources=[],notes="Listed on GTR's official Strava club page; not on the GTR website itself.",club_only=True)
# Padel
for d1,d2,div in [("2026-10-09","2026-10-11","age-group divisions"),("2026-10-16","2026-10-18","Open Division")]:
    add(title=f"Growthpoint SA National Padel Championships 2026 – {div}",category="sport",start_date=d1,end_date=d2,time="",town="Cape Town",venue="Padel365 Century City & Padel365 Richmond Park",venue_address="Century City, Cape Town",price_from="",ticket_url="",source_url="https://ctnews.co.za/south-africas-first-padel-nationals-coming-to-cape-town-with-r125000-prize-pool/",source_name="CT News",alt_sources=["https://everydaymzansi.co.za/padel-nationals-south-africa-2026/"],notes="Padel (racket sport): South Africa's first official national padel championships, R125,000 prize pool, organised by Padel365 with SAPA. Spectator/entry details not published.")
# Paddling
add(title="Cape Point Challenge 2026 – 52 km surfski race",category="sport",start_date="2026-12-19",end_date="2026-12-20",time="",town="Cape Town",venue="Scarborough/Witsand → Fish Hoek Beach",venue_address="Fish Hoek Beach, Cape Town",price_from="",ticket_url="https://capepointchallenge.com/",source_url="https://capepointchallenge.com/",source_name="Cape Point Challenge (official site)",alt_sources=[],notes="Paddling (surfski) race around Cape Point; race weekend 19/20 Dec (date set by conditions).")

# ---------------- MUT – Mountain Ultra Trail by UTMB (added 7 Oct 2026) ----------------
add(title="MUT – Mountain Ultra Trail by UTMB (163 / 98 / 58 / 44 / 25 / 11 km)",category="funrun",start_date="2027-05-28",end_date="2027-05-30",time="Miler Fri 12:00; MUT 100 Sat 05:00",town="George",venue="Outeniqua Park Stadium",venue_address="Outeniqua Park Stadium, George",price_from="",ticket_url="https://mut.utmb.world/registration",source_url="https://mut.utmb.world/races/mut100",source_name="MUT by UTMB (official site)",alt_sources=["https://mut.utmb.world/registration"],notes="Start/finish at Outeniqua Park Stadium. Miler (163 km) Fri 28 May 12:00; MUT 100 (98 km) Sat 29 May 05:00; MUT 60 and Marathon on Saturday; Challenge & Lite on Sun 30 May, starting at the Trail Kiosk. Registration open until 15 May 2027 or sold out.")

# ---------------- 2027 beyond February (Quicket sweep 7 Oct 2026) ----------------
QU="https://www.quicket.co.za/events/"
MV=dict(town="Cape Town",venue="Maynardville Open-Air Theatre",venue_address="Maynardville Park, Piers Rd, Wynberg, Cape Town",source_name="Quicket",alt_sources=[])
add(title="Maynardville 2027: Shakespeare's Macbeth",category="musical",start_date="2027-02-05",end_date="2027-03-13",time="20:15",price_from="R213",ticket_url=QU+"381057-maynardville-2027-shakespeares-macbeth/",source_url=QU+"381057-maynardville-2027-shakespeares-macbeth/",notes="Open-air Shakespeare (theatre, not a musical). Price as shown on Quicket.",**MV)
add(title="Maynardville 2027: Cape Town Opera – Vienna in the Park",category="concert",start_date="2027-03-07",end_date="2027-03-14",time="18:30",price_from="R298",ticket_url=QU+"382437-maynardville-2027-cape-town-opera-vienna-in-the-park/",source_url=QU+"382437-maynardville-2027-cape-town-opera-vienna-in-the-park/",**MV)
add(title="André & Tiaan – Vat My Saam",category="concert",start_date="2027-03-06",end_date="2027-03-07",time="19:00",town="Cape Town",venue="Ou Skip Holiday Resort",venue_address="1 Ou Skip Street, Melkbosstrand",price_from="R100",ticket_url=QU+"379665-andr-tiaan-vat-my-saam/",source_url=QU+"379665-andr-tiaan-vat-my-saam/",source_name="Quicket",alt_sources=[])
add(title="Anacy LIVE! at Café Roux",category="concert",start_date="2027-03-18",time="18:00",town="Cape Town",venue="Cafe Roux",venue_address="Chapmans Peak Dr, Noordhoek",price_from="R120",ticket_url=QU+"398685-anacy-live-caf-roux/",source_url=QU+"398685-anacy-live-caf-roux/",source_name="Quicket",alt_sources=[])
add(title="Cape Town Camerata Easter Concert",category="concert",start_date="2027-04-11",time="16:00",town="Cape Town",venue="Cape Town City Hall",venue_address="Darling Street, Cape Town City Centre",price_from="R120",ticket_url=QU+"393957-cape-town-camerata-easter-concert-at-the-cape-town-city-hall/",source_url=QU+"393957-cape-town-camerata-easter-concert-at-the-cape-town-city-hall/",source_name="Quicket",alt_sources=[])
add(title="Anna Davel – DIAMONDS: A Shirley Bassey Tribute",category="concert",start_date="2027-04-30",time="19:00",town="Jeffreys Bay",venue="Oase JBay (AGS)",venue_address="Dolly Varden Street, C-Place, Jeffreys Bay",price_from="R150",ticket_url=QU+"399102-anna-davel-diamonds-a-shirley-bassey-tribute/",source_url=QU+"399102-anna-davel-diamonds-a-shirley-bassey-tribute/",source_name="Quicket",alt_sources=[])
add(title="Totalsports Two Oceans Trail Run (24 / 18 / 12 km)",category="funrun",start_date="2027-04-02",time="24 km 07:00, 18 km 08:00, 12 km 08:30",town="Cape Town",venue="UCT Rugby Fields",venue_address="UCT Upper Campus, Rondebosch, Cape Town",price_from="R550",ticket_url="https://www.twooceansmarathon.org.za/",source_url="https://www.twooceansmarathon.org.za/qualifying-and-seeding-dates-confirmed-for-totalsports-two-oceans-marathon-powered-by-byd/",source_name="Two Oceans Marathon (official site)",alt_sources=["https://marathontours.com/en-gb/events/two-oceans-marathon/"],notes="Part of Two Oceans Event Week (31 Mar-4 Apr 2027). SA entry: 24 km R950, 18 km R750, 12 km R550. Entries open; capacity 1,500. Start times per Marathon Tours.")
add(title="Up The Creek Music Festival 2027",category="festival",start_date="2027-02-11",end_date="2027-02-14",time="",town="Swellendam",venue="Up the Creek venue camp (Breede River)",venue_address="Breede River, near Swellendam",price_from="R1,705",ticket_url="https://utc.howler.co.za/events/up-the-creek-music-festival-2027-d4d7",source_url="https://utc.howler.co.za/events/up-the-creek-music-festival-2027-d4d7",source_name="Howler",alt_sources=["https://www.upthecreek.co.za"],notes="Riverside camping music festival: 4 stages, 50+ bands. 18+. From R1,705 (Patron and Early tiers sold out).",lat=-34.1785,lng=20.4900,geo_source="event page")

# ---------------- Outeniqua Powervan (George) & Powervan Mossel Bay / ex Diaz Express (added 8 Oct 2026) ----------------
PVG="https://www.powervan.co.za/index.php/george/"; PVM="https://www.powervan.co.za/index.php/mosselbay/"
_all=_dates("2026-10-08",HORIZON,[0,1,2,3,4,5])
_sum=lambda d: not ("05"<=d[5:7]<="08")   # 1 Sep - 30 Apr timetable
PVGD=dict(town="George",venue="Outeniqua Transport Museum (Powervan George)",venue_address="2 Mission Road, George",price_from="R250 (child R220)",ticket_url=PVG,source_url=PVG,source_name="Outeniqua Powervan (official site)",alt_sources=["https://visitgeorge.co.za/directory/outeniqua-power-van/"])
_n="Rail-trolley trip up the Outeniqua Mountains to 'Topping' and back, ~2.5 h incl. ~30 min picnic stop at Power (bring a picnic). Bookings essential; report 30 min before departure. Fares R250 adult / R220 child 3-15 (valid 1 May-30 Nov 2026; later fares not yet published). Wednesday pensioner discount (not in school holidays). Public holidays use Saturday times. Departure point was temporarily moved to George Station during the 2026 museum closure - confirm when booking. WhatsApp 082 490 5627."
for wd,lab,tS,tW in [([0,1,2,3,4],"Mon-Fri","09:00 & 12:00","09:30 & 12:30"),([5],"Saturdays","08:30, 09:00, 12:00 & 12:30","09:00, 09:30, 12:30 & 13:00")]:
    for summer,t,season in [(True,tS,"1 Sep-30 Apr"),(False,tW,"1 May-31 Aug")]:
        occ=[d for d in _all if _dt.date.fromisoformat(d).weekday() in wd and _sum(d)==summer]
        if not occ: continue
        add(title=f"Outeniqua Powervan mountain rail trip, George ({lab})",category="nature",start_date=occ[0],end_date=occ[-1],occurrences=occ,recurrence=f"{lab}, departures {t} ({season} timetable)",time=t,notes=_n,**PVGD)
PVMD=dict(town="Hartenbos",venue="Hartenbos Station (Powervan Mossel Bay, ex Diaz Express)",venue_address="Port Natal Avenue, Hartenbos",ticket_url=PVM,source_url=PVM,source_name="Outeniqua Powervan – Mossel Bay (official site)",alt_sources=["https://www.transplo.com/ZA/Hartenbos/775998325815871/Diaz-Express"])
_m="Rail-trolley excursion Hartenbos → Glentana / Great Brak along the coast, ~2.5 h. Bookings close at midnight the day before. Times are from Powervan Mossel Bay's Facebook posts (the website gives days and fares only). Its posts say trips run all year except the December school holidays - check before booking. Pensioner (Wed) and ATKV-guest rates R220. Tel 083 260 5716 / 082 450 7778."
occ=_dates("2026-10-08",HORIZON,[0,2,4])
add(title="Powervan Mossel Bay breakfast/lunch rail excursion (Hartenbos → Glentana)",category="nature",start_date=occ[0],end_date=occ[-1],occurrences=occ,recurrence="Mon, Wed & Fri: breakfast 08:30 (lunch trip time not published)",time="08:30 (breakfast trip)",price_from="R250 (child R220)",notes="Breakfast at Seeplaas; lunch at Santos Express from 1 Oct 2026. "+_m,**PVMD)
occ=_dates("2026-10-08",HORIZON,[1,3,5])
add(title="Powervan Mossel Bay picnic rail trip (Hartenbos → Glentana)",category="nature",start_date=occ[0],end_date=occ[-1],occurrences=occ,recurrence="Tue, Thu & Sat: 09:00, 12:00 & 15:00",time="09:00, 12:00 & 15:00",price_from="R250 (child R220)",notes=_m,**PVMD)

# ---------------- Stock car / oval dirt racing + George Showgrounds (added 7 Oct 2026) ----------------
_MSA="https://www.motorsport.co.za/wp-content/uploads/2026/10/2026-MSA-Annual-Events-Calendar-01.10.2026.pdf"
add(title="George Motor Club: Champion of Champions – WC Regional & club oval dirt (stock car) championships",category="sport",
    start_date="2026-12-18",end_date="2026-12-19",time="17:00-23:00",town="George",venue="George Motor Club oval track, George Showgrounds",
    venue_address="George Showgrounds, R102 (Old Airport Road), Groeneweide Park, George",price_from="",
    ticket_url="https://georgemotorclub.racing/race-calendar/",
    source_url="https://www.motorsport.co.za/event/wc-regional-george-mc-club-oval-dirt-championships-champion-of-champions/",source_name="Motorsport South Africa",
    alt_sources=[_MSA,"https://georgemotorclub.racing/race-calendar/","https://www.motorsport.co.za/venue/george-showgrounds-george/"],
    notes="Stock car oval dirt racing, WC regional & George MC club championships. Times 17:00-23:00 from the MSA 2026 events calendar (01.10.2026). Spectator prices for 2026 not yet published for this meeting (earlier 2026 George MC meetings: adults R100, kids under 12 R50). Info: Antoinette 073 455 8944, georgemotorklub@gmail.com.")
for _d,_n in [("2026-10-31","Sat 31 Oct. The MSA PDF calendar (01.10.2026) lists the venue as 'Redrock Raceway, Oudtshoorn'; the MSA event page says Arnold de Jager Oval Track, so check with the club before going."),
              ("2026-11-29","Listed as Sunday 29 Nov on MSA.")]:
    add(title="Oudtshoorn Motor Club – WC Regional & club oval dirt (stock car) championships",category="sport",
        start_date=_d,time="17:00-23:00",town="Oudtshoorn",venue="Arnold de Jager Oval Track",venue_address="Arnold de Jager Oval Track, Oudtshoorn",price_from="",
        ticket_url="",source_url="https://www.motorsport.co.za/event/wc-regional-oudtshoorn-motor-club-oval-dirt-championships-"+("3/" if _d<"2026-11" else "4/"),
        source_name="Motorsport South Africa",alt_sources=[_MSA,"https://www.motorsport.co.za/organizer/do4sa-oudts/"],
        notes="Stock car oval dirt racing. Times 17:00-23:00 from the MSA 2026 events calendar. "+_n+" Organiser: Oudtshoorn Motor Club (Ina Barnard 082 829 1090, secretaryodnmc@gmail.com). Spectator prices not published.")
add(title="George Agricultural Show 2027 (George Landbouskou)",category="festival",start_date="2027-08-26",end_date="2027-08-28",time="",
    town="George",venue="George Showgrounds",venue_address="George Skougronde, R102, Groeneweide Park, George",price_from="",
    ticket_url="https://georgelandbouskou.co.za/",source_url="https://georgelandbouskou.co.za/",source_name="George Landbouskou (official)",
    notes="Annual agricultural show by the Outeniqua Agricultural Society: livestock, equestrian, machinery, crafts, food, music and sport. 2027 dates are from the official site; programme and tickets not yet published. Info: 044 873 4165, info@georgelandbouskou.co.za.")

# ---------------- KKNK 2027 (added 8 Oct 2026) ----------------
add(title="KKNK 2027 – Klein Karoo Nasionale Kunstefees (31st edition)",category="festival",start_date="2027-03-23",end_date="2027-03-27",time="",
    town="Oudtshoorn",venue="KKNK festival venues across Oudtshoorn",venue_address="KKNK office: 217 Jan van Riebeeck Road, Oudtshoorn",price_from="",
    ticket_url="https://www.kknk.co.za/",source_url="https://www.kknk.co.za/en/kknk-programaansoeke/",source_name="KKNK (official site)",
    alt_sources=["https://www.kknk.co.za/en/","https://www.kknk.co.za/kknk-programaansoeke/"],
    notes="South Africa's biggest Afrikaans arts festival: theatre, music, visual art, family entertainment and the free Kuierkol. The 31st KKNK runs Tue 23 to Sat 27 Mar 2027, five days (2026 ran eight days). Programme, prices and tickets not yet published (checked 8 Oct 2026). Info: 044 203 8600, info@kunste.org.za.")

# ---------------- Mossel Bay clubs / nightlife (added 8 Oct 2026) ----------------
# Sky Lounge karaoke: weekly Sunday series on the Visit Mossel Bay calendar (dates listed there 11 Oct 2026 - 28 Feb 2027).
occ=[d for d in _dates("2026-10-11","2027-02-28",[SUN])]
add(title="Karaoke Night @ Sky Lounge (DJ Melly D & DJ KCG)",category="concert",start_date=occ[0],end_date=occ[-1],occurrences=occ,
    recurrence="Every Sunday, 18:00-23:30",time="18:00-23:30",town="Mossel Bay",venue="Sky Lounge",
    venue_address="29 Essenhout Street, Heiderand, Mossel Bay",price_from="",ticket_url="",
    source_url=MB+"karaoke-night-sky-lounge-2/2026-10-11/",source_name="Visit Mossel Bay (tourism calendar)",
    notes="Karaoke with DJs. No under-18s, no boot parties. Weekly dates are listed on Visit Mossel Bay to 28 Feb 2027. The venue street address comes from directory listings (the tourism listing says only 'Mossel Bay'). Info: 079 508 2412.")
add(title="AMA-1K Comedy Night (Vusi Oulik, Phanjile, Lukhanyo, Dabane; host Moola)",category="arts",start_date="2026-10-30",time="18:00",
    town="Mossel Bay",venue="Bravo Lounge, Garden Route Casino",venue_address="1 Pinnacle Point Road, Mossel Bay",price_from="R150",
    ticket_url="https://www.webtickets.co.za/v2/event.aspx?itemid=1602614247",source_url="https://www.webtickets.co.za/v2/event.aspx?itemid=1602614247",
    source_name="Webtickets",notes="South African stand-up comedy night in the casino's entertainment lounge. Tickets via Webtickets / Pick n Pay.")
add(title="Chapter One – Day One live music experience",category="concert",start_date="2026-11-08",time="18:00-21:00",
    town="Mossel Bay",venue="Bravo Lounge, Garden Route Casino",venue_address="1 Pinnacle Point Road, Mossel Bay",price_from="",ticket_url="",
    source_url=MB+"chapter-one/",source_name="Visit Mossel Bay (tourism calendar)",
    notes="Day One's first live-music show in Mossel Bay: independent South African artists with live performances, artist stories and audience interaction, plus an online stream. Organiser Day One: 061 292 3810. Venue: 044 606 7777.")

# ---------------- Listing sites sweep (8 Oct 2026): gardenroute.com/event, gardenrouteguide.co.za, visitmosselbay.co.za/events, ontheroute.co.za ----------------
GRC="https://www.gardenroute.com/"
GRG="https://www.gardenrouteguide.co.za/garden-route-events/"
OTR8="https://www.ontheroute.co.za/your-garden-route-event-guide-8-october/"
_S_GRC="GardenRoute.com (events listing)"; _S_MB="Visit Mossel Bay (tourism calendar)"; _S_OTR="On The Route (Garden Route event guide)"; _S_GRG="Garden Route Guide (events page)"
# --- one-off events ---
add(title="Atlantic Rail Trip – SC Rail steam train 'Sylvia' (Hartenbos → Santos)",category="nature",start_date="2026-10-09",time="09:00 and 12:00 departures",
    town="Hartenbos",venue="Hartenbos old train station (Hennie's)",venue_address="Port Natal Avenue, Hartenbos",price_from="R195",ticket_url="https://scrail.co.za/list-view/",
    source_url=MB+"atlantic-rail-trip-11/2026-10-09/1/",source_name=_S_MB,alt_sources=["https://scrail.co.za/list-view/"],notes="Coastal steam-train trip along the bay. Two departures. Book via SC Rail.")
add(title="Blithe Spirit (Noël Coward comedy)",category="arts",start_date="2026-10-06",end_date="2026-10-10",time="19:30",town="Plettenberg Bay",venue="St Peter's Church",
    venue_address="Church Street, Plettenberg Bay",price_from="R350",ticket_url="",source_url=OTR8,source_name=_S_OTR,alt_sources=[OTR],notes="Nightly 6-10 Oct. Tickets at Barney's Kiosk or Quicket.")
add(title="Southern Cape Coin Show",category="community",start_date="2026-10-10",time="10:00-16:00",town="Mossel Bay",venue="Bahia Bleu",venue_address="Diaz Beach, Mossel Bay",
    price_from="",ticket_url="",source_url=MB+"southern-cape-coin-show/",source_name=_S_MB,alt_sources=[OTR8],notes="Mossel Bay's first coin show: dealer tables, displays and free valuations.")
add(title="Country Sokkie Evening at La Bosca",category="concert",start_date="2026-10-10",time="19:00-23:00",town="Sedgefield",venue="La Bosca, Luna Verde Farm",
    venue_address="Barrington Road, Sedgefield",price_from="R80",ticket_url="",source_url=OTR8,source_name=_S_OTR,alt_sources=[OTR],notes="Country sokkie dance night on the farm. R80 adults, R40 children 6-12.")
add(title="Garden Route Armwrestling Tournament",category="sport",start_date="2026-10-10",time="Weigh-ins from 08:30, tournament 10:00",town="Klein Brak",
    venue="Mooiuitsig Restaurant, Brinkley's River Village",venue_address="1 Old George Road, Klein Brak River",price_from="R100",ticket_url="",source_url=OTR8,source_name=_S_OTR,
    alt_sources=[OTR],notes="Entry R100/R150 per competitor; spectators R100.")
add(title="MRC Rugby Expo",category="sport",start_date="2026-10-10",end_date="2026-10-11",time="From 09:00",town="George",venue="Pacaltsdorp Sportgronde",
    venue_address="66 Olympic Street, Pacaltsdorp, George",price_from="R50",ticket_url="",source_url=OTR8,source_name=_S_OTR,notes="Two-day rugby expo. R50 adults.")
add(title="Wilderness Chess Club Freestyle Chess960 Tournament",category="sport",start_date="2026-10-11",time="",town="Wilderness",venue="Fairy Knowe Hotel",
    venue_address="1 Dumbleton Road, Wilderness",price_from="R200",ticket_url="https://www.toodoo.co.za/wilderness-chess960/",source_url="https://www.toodoo.co.za/wilderness-chess960/",
    source_name="toodoo.co.za",alt_sources=[GRC+"wilderness-chess-club-freestyle-chess960-tournament-from-11th-oct-2026-till_event_op_view_id_3932",OTR8],
    notes="Five-round unrated Chess960 tournament, 25 min + 5 s. Registration closes 23:59 Thu 8 Oct (or when full).")
add(title="Studietrust Gholfdag (golf day)",category="sport",start_date="2026-10-16",time="11:00-14:00",town="Mossel Bay",venue="Mossel Bay Golf Club",price_from="",ticket_url="",
    source_url=MB+"studietrust-gholfdag/",source_name=_S_MB,notes="Fundraising golf day for Studietrust.")
for slug,t,d,tm in [("song-sung-blue","Song Sung Blue","2026-10-16","19:00"),("hamnet-at-the-blue-shed","Hamnet","2026-10-23","19:15"),
                    ("beetlejuice","Beetlejuice","2026-10-30","19:15"),("bakgat","Bakgat","2026-11-13","19:30")]:
    add(title=f"Blue Shed spring movies: {t}",category="film",start_date=d,time=tm,town="Mossel Bay",venue="The Blue Shed (Open Plan Pictures)",venue_address="33 Bland Street, Mossel Bay",
        price_from="R100",ticket_url="https://openplanpictures.co.za/",source_url=MB+slug+"/",source_name=_S_MB,alt_sources=["https://openplanpictures.co.za/"]+([OTR8] if slug=="song-sung-blue" else []),
        notes="Indoor film screening in Open Plan Pictures' spring season at the Blue Shed Coffee Roastery.")
add(title="Blue Shed spring movies: The Secret Life of Pets (bring your pet)",category="film",start_date="2026-11-06",time="19:15",town="Mossel Bay",venue="The Blue Shed (Open Plan Pictures)",
    venue_address="33 Bland Street, Mossel Bay",price_from="R100",ticket_url="https://www.quicket.co.za/events/394628/",source_url="https://www.quicket.co.za/events/394628/",source_name="Quicket",
    alt_sources=[MB+"secret-life-of-pets/"],notes="Pet-friendly screening. Date and time per Quicket; Visit Mossel Bay lists Tue 3 Nov 19:30, so check before you go.")
add(title="Prince George Monumental (100-miler trail run)",category="funrun",start_date="2026-10-17",time="",town="Oudtshoorn",venue="Highgate Ostrich Show Farm",price_from="",
    ticket_url="https://www.princegeorge.co.za/",source_url="https://www.princegeorge.co.za/",source_name="Prince George (official site)",alt_sources=[GRG],notes="Ultra trail race (100 miles) in the Klein Karoo.")
add(title="Topper Nationals (sailing)",category="sport",start_date="2026-10-17",end_date="2026-10-18",time="10:00-17:00",town="Mossel Bay",venue="Santos Beach",venue_address="Santos Road, Mossel Bay",
    price_from="",ticket_url="",source_url=MB+"the-topper-nationals-in-mosselbay/2026-10-17/",source_name=_S_MB,alt_sources=[OTR8],notes="National championship for Topper dinghies, hosted with the Mossel Bay Sailing Club / Skipper Foundation. Spectators welcome on the beachfront.")
add(title="Schalk Bezuidenhout: Hey Hey Divorcé at Simola (stand-up comedy)",category="arts",start_date="2026-10-20",time="20:00 (doors 19:00)",town="Knysna",venue="Simola Hotel, Country Club & Spa",
    venue_address="Simola, Knysna",price_from="R300",ticket_url="https://www.quicket.co.za/events/375253-hey-hey-divorce-schalk-bezuidenhout-knysna/",source_url=OTR8,source_name=_S_OTR,alt_sources=["https://www.quicket.co.za/events/375253-hey-hey-divorce-schalk-bezuidenhout-knysna/"],notes="Knysna date of the tour; separate from the 19 Oct Fancourt and 21-23 Oct George shows.")
_fw=["2026-10-23","2026-11-27"]
add(title="Food & Wine Pairing Evening at Chefs Emporium",category="community",start_date=_fw[0],end_date=_fw[-1],occurrences=_fw,recurrence="23 Oct 18:00-20:00; 27 Nov 20:00",
    time="23 Oct 18:00-20:00; 27 Nov 20:00",town="Mossel Bay",venue="Chefs Emporium (Bahia Bleu)",venue_address="1 Beach Road, E Blvd, Diaz Beach, Mossel Bay",price_from="R350",ticket_url="",
    source_url=MB+"food-wine-pairing-evening/",source_name=_S_MB,notes="Paired dinner with Jordan Chameleon wines. Bookings via WhatsApp 063 298 4448.")
add(title="Art Workshop with Maria",category="arts",start_date="2026-10-24",time="09:00-14:00",town="Mossel Bay",venue="House of Maria",venue_address="29 Marsh Street, Mossel Bay",price_from="R3600",
    ticket_url="",source_url=MB+"art-workshop-with-maria-2026/2026-10-24/",source_name=_S_MB,notes="Day-long art workshop.")
add(title="SACBW Gala Awards 2026",category="community",start_date="2026-10-24",time="18:30-22:00",town="Mossel Bay",venue="Diaz Hotel and Resort",venue_address="1 Beach East Blvd, Die Voor Bay, Mossel Bay",
    price_from="",ticket_url="",source_url=MB+"sacbw-gala-awards-2026/",source_name=_S_MB,alt_sources=["https://www.facebook.com/sacbwWC"],notes="SA Council for Business Women gala awards evening. The listing doesn't say whether tickets are public.")
add(title="The Complete Works of William Shakespeare (Abridged)",category="arts",start_date="2026-10-24",end_date="2026-10-25",time="From 15:00",town="Knysna",venue="St George's Anglican Church",
    venue_address="10 Main Road, Knysna",price_from="",ticket_url="https://www.quicket.co.za/events/390568-the-complete-works-of-william-shakespeare-abridged/",
    source_url="https://www.quicket.co.za/events/390568-the-complete-works-of-william-shakespeare-abridged/",source_name="Quicket",
    alt_sources=[GRC+"complete-works-of-william-shakespeare-abridged-from-24th-oct-2026-till-25th-oct-2026_event_op_view_id_3917"],notes="Comedy romp through all of Shakespeare's plays.")
add(title="Night of 1000 Owls – Raptor Rescue art exhibition & fundraiser",category="arts",start_date="2026-10-27",end_date="2026-10-30",time="",town="Plettenberg Bay",venue="The Heath, Harkerville",
    price_from="",ticket_url="",source_url=OTR8,source_name=_S_OTR,notes="Owl-inspired art exhibition and fundraiser for Raptor Rescue, part of the birding festival.")
add(title="Rhodes Dryland Traverse (multi-day trail run)",category="funrun",start_date="2026-10-29",end_date="2026-11-01",time="",town="Oudtshoorn",venue="Cango Caves into the Swartberg",
    price_from="",ticket_url="",source_url=OTR8,source_name=_S_OTR,notes="Multi-day trail run from the Cango Caves into the Swartberg.")
add(title="SA National Criterium Championships (road cycling)",category="sport",start_date="2026-10-31",end_date="2026-11-01",time="",town="Mossel Bay",
    venue="George Road circuit, De Bakke–Santos (race village at Santos Beach)",venue_address="George Road, Santos Beach, Mossel Bay",
    price_from="",ticket_url="https://www.easyreg.co.za/events/south-african-national-criterium-championships-2026",
    source_url="https://www.edencycling.co.za/sa-nationals-criterium-2026-mosselbay/",source_name="Eden Cycling Association",
    alt_sources=[MB+"sa-national-criterium-championships/",OTR8],
    notes="Relocated from George (Cornerstone) to Mossel Bay: ±3.5 km closed circuit on George Road with a race village at Santos Beach. Sat 31 Oct Veterans, Masters and the C2C Youth Criterium; Sun 1 Nov Junior, U23 and Elite. Community outride Fri 30 Oct from Diaz Hotel (registration also at Diaz Hotel). Online entries close 27 Oct.")
add(title="Woord in Waarheid Damestee (ladies' tea)",category="community",start_date="2026-10-31",time="10:00-12:00",town="Mossel Bay",venue="Mossel Bay Town Hall",venue_address="Wassung Street, Mossel Bay",
    price_from="R200",ticket_url="",source_url=MB+"woord-in-waarheid-damestee/",source_name=_S_MB,notes="R200 per person; table of 10 R1,800.")
add(title="Asanda Bam live at The White House Theatre (jazz)",category="concert",start_date="2026-10-31",time="18:00",town="Plettenberg Bay",venue="The White House Theatre",price_from="R250",ticket_url="",
    source_url=GRC+"asanda-bam-at-white-house-theatre-from-31st-oct-2026-till_event_op_view_id_3924",source_name=_S_GRC,notes="Tickets via Quicket or The Old House Shop.")
add(title="Bassline Society – Trick or Treat Halloween party",category="concert",start_date="2026-10-31",time="",town="Wilderness",venue="Beach House Bar & Kitchen (Wilderness Beach House Backpackers)",price_from="R100",ticket_url="",
    source_url=GRC+"bassline-society---trick-or-treat-from-31st-oct-2026-till_event_op_view_id_3922",source_name=_S_GRC,notes="Halloween vinyl house-music party with best-dressed prizes. R100 entry. Line-up and time still to be announced.")
add(title="Dirk van der Westhuizen at ReedValley",category="concert",start_date="2026-11-06",time="20:00",town="Mossel Bay",venue="ReedValley",price_from="",
    ticket_url="https://www.reedvalley.com/ots/order.php?vendor=1&show=902",source_url="https://www.reedvalley.com/ots/order.php?vendor=1&show=902",source_name="ReedValley (tickets)",
    alt_sources=[GRC+"dirk-van-der-westhuizen-by-reedvalley-from-6th-nov-2026-till_event_op_view_id_3952"],notes="Afrikaans party music, his first show at ReedValley. Wine and food on site.")
add(title="A Night of Comedy with Alan Committie",category="arts",start_date="2026-11-07",time="20:00",town="Knysna",venue="Simola Hotel, Country Club & Spa",venue_address="Simola, Knysna",price_from="",
    ticket_url="https://www.quicket.co.za/events/377526-a-night-of-comedy-with-alan-committie-knysna/",source_url="https://www.quicket.co.za/events/377526-a-night-of-comedy-with-alan-committie-knysna/",
    source_name="Quicket",alt_sources=[GRC+"night-of-comedy-with-alan-committie-from-7th-nov-2026-till_event_op_view_id_3919"],notes="All-new stand-up show.")
add(title="Holistic (Wellness) Expo Plettenberg Bay",category="community",start_date="2026-11-07",end_date="2026-11-08",time="",town="Plettenberg Bay",venue="Plettenberg Bay (venue per organiser)",
    price_from="Free entry",ticket_url="",source_url="https://plett.wellnessexpo-sa.co.za/",source_name="Wellness Expo SA",alt_sources=[GRC+"holistic-expo-plettenberg-bay-from-7th-nov-2026-till-8th-nov-2026_event_op_view_id_3898",OTR8],
    notes="Wellness practitioners, healers and makers. First expo outside Mossel Bay. Free for the public.")
add(title="Knysna Extreme Triathlon",category="sport",start_date="2026-11-07",time="",town="Knysna",venue="Knysna estuary and surrounds",price_from="R5750",ticket_url="https://entrytickets.net/knysnaextreme",
    source_url="https://entrytickets.net/knysnaextreme",source_name="Entrytickets",alt_sources=[GRC+"knysna-extreme-triathlon-from-7th-nov-2026-till_event_op_view_id_3827",GRG,OTR8],
    notes="5 km swim, 174 km cycle, 50 km run. Individual entry R5,750; entries close 14 Oct.")
add(title="Rest and Restore – women's retreat",category="community",start_date="2026-11-20",end_date="2026-11-22",time="",town="The Crags",venue="Good Earth Farm",price_from="",ticket_url="",
    source_url=OTR8,source_name=_S_OTR,notes="Three-day women's retreat on a sustainability farm.")
add(title="Dance Through the Decades (Elle Dance Academy)",category="arts",start_date="2026-11-21",end_date="2026-11-22",time="",town="Sedgefield",venue="Elle Dance Academy show (Sedgefield)",price_from="",ticket_url="",
    source_url=GRC+"dance-through-decades-from-21st-nov-2026-till-22nd-nov-2026_event_op_view_id_3930",source_name=_S_GRC,notes="Dance show covering 1960-2010. Times and prices still to be announced. Enquiries: Rezelle 072 381 8720.")
add(title="ISUZU IRONMAN 70.3 Mossel Bay",category="sport",start_date="2026-11-22",time="06:00",town="Mossel Bay",venue="Santos Beach",venue_address="Santos Road, Mossel Bay",price_from="",
    ticket_url="https://www.ironman.com/races/im703-mossel-bay",source_url=MB+"ironman-70-3-mossel-bay/",source_name=_S_MB,alt_sources=["https://www.ironman.com/races/im703-mossel-bay",GRG,OTR8],
    notes="Half-distance triathlon: sea swim, coastal cycle and run through town. Spectating is free.")
add(title="MossJazz Golf Day",category="sport",start_date="2026-11-26",time="08:00",town="Mossel Bay",venue="Pinnacle Point Golf Estate",venue_address="1 Pinnacle Road, Pinnacle Point Estate, Mossel Bay",
    price_from="",ticket_url="",source_url=MB+"mossjazz-golf-day/",source_name=_S_MB,notes="Golf day linked to MosJazz week.")
add(title="Universal Frequencies 2026 (psytrance festival)",category="festival",start_date="2026-11-27",end_date="2026-11-29",time="Fri 12:00 – Sun 18:00",town="Ladismith",venue="Karoo 62 Escape",
    venue_address="Route 62, Ladismith",price_from="",ticket_url="https://www.quicket.co.za/events/342747-universal-frequencies-2026/",source_url="https://www.quicket.co.za/events/342747-universal-frequencies-2026/",
    source_name="Quicket",alt_sources=[GRC+"universal-frequencies-2026-from-27th-nov-2026-till-29th-nov-2026_event_op_view_id_3918"],notes="Psytrance camping festival in aid of Global Reboot. Klein Karoo.")
add(title="Ochre Origins – opening exhibition at Ochre Contemporary (Diane Victor)",category="arts",start_date="2026-12-11",end_date="2026-12-16",time="",town="Mossel Bay",venue="WayOut Studios",
    venue_address="Unit 6&7, Trimenco Park, 11 Parson Lane, Mossel Bay",price_from="",ticket_url="",source_url=MB+"ochre-origins-opening-exhibition-at-ochre-contemporary/",source_name=_S_MB,notes="Opening exhibition of the new Ochre Contemporary gallery.")
for d,town,nm in [("2026-12-14","George","George Street Mile"),("2026-12-16","Oudtshoorn","Klein Karoo Street Mile"),("2026-12-18","Hartenbos","ATKV Street Mile")]:
    add(title=f"Eden Street Mile Series: {nm}",category="funrun",start_date=d,time="",town=town,venue=f"Street course, {town}",price_from="",ticket_url="",
        source_url="https://www.facebook.com/events/1676645959942885/",source_name="Eden Street Mile Series (Facebook)",alt_sources=[GRC+"atkv-street-mile-from-18th-dec-2026-till_event_op_view_id_3861"],
        notes="1-mile road race; part of a three-race series (George 14 Dec, Oudtshoorn 16 Dec, Hartenbos 18 Dec). Elite, university, school and social runners. Prize purse over R60,000.")
add(title="Vortex Open Source 2026 (trance festival)",category="festival",start_date="2026-12-18",end_date="2026-12-20",time="Fri 10:00 – Sun 16:00",town="Ladismith",venue="Karoo 62 Escape",
    venue_address="Route 62, Ladismith",price_from="",ticket_url="https://www.quicket.co.za/events/386068-vortex-open-source-2026",source_url="https://www.quicket.co.za/events/386068-vortex-open-source-2026",
    source_name="Quicket",alt_sources=[GRC+"vortex-open-source-2026-from-18th-dec-2026-till-20th-dec-2026_event_op_view_id_3923"],notes="Summer-solstice Open Source gathering (since 1995), Vortex's 30th year. Klein Karoo.")
# Punt in die Wind (Mossel Bay) individual shows from the Visit Mossel Bay calendar
for slug,t,d,tm,ven,tix in [
  ("meerkat-petra-at-punt-in-die-wind-festival","Meerkat Petra","2026-12-19","20:00","Mossel Bay Stadsaal (Town Hall)","https://itickets.co.za/events/486591"),
  ("ouma-die-ou-koeie-met-margit-meyer-rodenbeck","Ouma & die Ou Koeie (Margit Meyer-Rödenbeck)","2026-12-21","","Punt in die Wind venue (see listing)",""),
  ("mel-die-storieverteller-2","Mel die Storieverteller","2026-12-21","20:00","Mossel Bay Stadsaal (Town Hall)",""),
  ("liewe-heksie-with-margit-meyer-rodenbeck","Liewe Heksie (Margit Meyer-Rödenbeck)","2026-12-22","10:00","Mossel Bay Stadsaal (Town Hall)",""),
  ("geagte-kampeerders-2","Geagte Kampeerders (Wynand van Vollenstee & Thiart Li)","2026-12-22","15:00","Mossel Bay Town Hall","https://itickets.co.za/events/486204"),
  ("tillie-matilda","Tillie / Mathilda (Amanda Strydom & Je-Ani Swiegelaar)","2026-12-22","20:00","Mossel Bay Town Hall","https://itickets.co.za/events/486202"),
  ("sielskos-dames-oggend","SielsKos Dames Oggend (Hannes van Wyk)","2026-12-24","10:00","Mossel Bay Town Hall","https://itickets.co.za/events/486212")]:
    add(title=t,category="arts",start_date=d,time=tm,town="Mossel Bay",venue=ven,venue_address=("101 Marsh Street, Mossel Bay" if "Stadsaal" in ven else ("Wassung Street, Mossel Bay" if "Town Hall" in ven else "")),
        price_from="",ticket_url=tix,source_url=MB+slug+"/",source_name=_S_MB,alt_sources=([tix] if tix else [])+([OTR8] if "Tillie" in t else []),notes="Show at the Punt in die Wind Kunste-Week (19-26 Dec).")
# 2027
add(title="Attakwas Extreme (MTB, 121 km)",category="sport",start_date="2027-01-16",time="06:30",town="Oudtshoorn",
    venue="Oudtshoorn (start) to Pine Creek, Groot Brak",venue_address="Oudtshoorn",price_from="R2450",
    ticket_url="https://www.entryninja.com/events/83328",
    source_url="https://www.entryninja.com/events/83328",source_name="Entry Ninja",
    alt_sources=["http://atta.co.za",OTR8],
    notes="One-day extreme mountain-bike race from Oudtshoorn to the coast, 121 km with 2,900 m of climbing. Start 06:30. The Half (47 km) and Mini (32.3 km) start later the same day at Pine Creek, Groot Brak, and are listed separately.",
    lat=-33.6007225,lng=22.2026347,geo_source="event page")
add(title="PE Plett MTB stage race",category="sport",start_date="2027-02-17",end_date="2027-02-21",time="Registration 17 Feb; stage 1 starts 18 Feb 08:00",town="Nature's Valley",venue="St Francis Links → Nature's Valley Rest Camp",
    price_from="",ticket_url="https://www.peplett.co.za/",source_url="https://www.peplett.co.za/",source_name="PE Plett (official site)",alt_sources=[OTR8],notes="Four-stage mountain-bike race from St Francis Bay to Nature's Valley (finish).")
add(title="Rattle and Rust Rally 2027",category="sport",start_date="2027-04-22",end_date="2027-04-25",time="08:00-17:00",town="Mossel Bay",venue="Bartelsfontein Farm",venue_address="Route R327, Bartelsfontein, Mossel Bay",
    price_from="",ticket_url="https://rattleandrustrally.co.za/",source_url=MB+"rattle-and-rust-rally-2027/",source_name=_S_MB,alt_sources=["https://rattleandrustrally.co.za/"],notes="Vintage and classic vehicle rally weekend.")
add(title="Knysna Oyster Festival 2027",category="festival",start_date="2027-07-02",end_date="2027-07-11",time="",town="Knysna",venue="Venues across greater Knysna",price_from="",ticket_url="https://www.knysnaoysterfestival.co.za/",
    source_url="https://www.knysnaoysterfestival.co.za/",source_name="Knysna Oyster Festival (official site)",alt_sources=[GRG],notes="Ten-day festival of food, sport and family events.")
add(title="Storms River Traverse 2027 (3-day MTB)",category="sport",start_date="2027-07-30",end_date="2027-08-01",time="",town="Storms River",venue="Tsitsikamma Village Inn",price_from="",
    ticket_url="https://www.stormsrivertraverse.co.za/",source_url="https://www.stormsrivertraverse.co.za/",source_name="Storms River Traverse (official site)",alt_sources=[GRG],notes="Three-day mountain-bike stage race.")
# Ongoing town-wide programmes (Mossel Bay), listed on ontheroute.co.za
add(title="Mossel Bay Sport and Recreation Festival",category="sport",start_date="2026-09-16",end_date="2026-10-18",time="Daily 08:00-17:00",town="Mossel Bay",venue="Various venues",price_from="",ticket_url="",
    source_url="https://www.ontheroute.co.za/events-calendar/",source_name="On The Route (events calendar)",notes="Town-wide programme of more than fifty sports and recreation activities: rugby, cycling, athletics, water sports and more.")
add(title="Mossel Bay Arts Festival (Arts Month)",category="festival",start_date="2026-09-23",end_date="2026-11-08",time="Times vary by programme",town="Mossel Bay",venue="Various venues",price_from="",ticket_url="",
    source_url="https://www.ontheroute.co.za/events-calendar/",source_name="On The Route (events calendar)",notes="Six weeks of exhibitions, performances and workshops across town.")
# --- weekly series ---
# All parkruns in the Garden Route district + Kouga (Jeffreys Bay / St Francis), from parkrun.co.za event pages; coordinates from parkrun's event map (images.parkrun.com/events.json).
# parkrun South Africa lists no junior (2 km Sunday) events.
_PR=[("hartenboschvillage","Hart & Bosch Village parkrun","Hartenbos","Hart & Bosch Village","R102, Hartenbos",-34.1126,22.1062,""),
    ("curromosselbayschool","Curro Mossel Bay School parkrun","Mossel Bay","Curro Mossel Bay School","2 Seemeeu Street, Heiderand, Mossel Bay",-34.1927,22.1103,""),
    ("bongamereserve","Bon Game Reserve parkrun","Mossel Bay","Bon Game Reserve","Near the Gourits River Bridge (N2)",-34.182,21.7528,""),
    ("george","George parkrun","George","Garden Route Botanical Garden","49 Caledon Street, George",-33.9454,22.4648,""),
    ("knysna","Knysna parkrun","Knysna","George Rex Drive","George Rex Drive, Knysna",-34.0459,23.0693,""),
    ("harkerville","Harkerville parkrun","Plettenberg Bay","Harkerville Market","N2, opposite Airport Road, Plettenberg Bay",-34.0384,23.2413," No dogs."),
    ("stilbaaiwestbeach","Stilbaai West Beach parkrun","Still Bay","Stilbaai West Beach","Waterkant Street, Stilbaai",-34.3838,21.4227,""),
    ("hopkinsland","Hopkins Land parkrun","Witsand","Hopkins Land","End of Moodie Street, Witsand / Port Beaufort",-34.3921,20.8384," June to October fog is common, and the Malgas pont can cause delays: allow extra driving time."),
    ("stormsriver","Storms River parkrun","Storms River","MTO Lottering plantation (Block L)","North of the N2, opposite the Storms River Village entrance",-33.966,23.8868,""),
    ("stfrancis","St Francis parkrun","St Francis Bay","St Francis Links","St Francis Links, St Francis Bay",-34.1623,24.8154,""),
    ("mentorscountryestate","Mentors Country Estate parkrun","Jeffreys Bay","Mentors Country Estate","Corner of N2 Jeffreys Bay main off-ramp and St Francis Road, Jeffreys Bay",-34.017,24.8929,"")]
for slug,nm,town,venue,addr,la,lo,extra in _PR:
    occ=_dates("2026-10-10",HORIZON,[SAT])
    add(title=nm,category="funrun",start_date=occ[0],end_date=occ[-1],occurrences=occ,recurrence="Every Saturday, 08:00",time="08:00",town=town,venue=venue,venue_address=addr,
        lat=la,lng=lo,geo_source="parkrun event map",price_from="Free (register once)",ticket_url="",source_url=f"https://www.parkrun.co.za/{slug}/",source_name="parkrun",
        alt_sources=([MB+"bon-game-reserve-park-run/2026-10-10/"] if slug=="bongamereserve" else ([GRG] if slug in ("hartenboschvillage","curromosselbayschool","george","knysna","harkerville") else [])),
        notes="Free weekly 5 km walk/run. Register with parkrun once and bring your barcode."+extra)
# Oudtshoorn parkrun starts 07:00 October-March and 08:00 April-September (per its parkrun page).
_o=_dates("2026-10-10",HORIZON,[SAT])
for occ,tm in [([d for d in _o if d[5:7] in ("10","11","12","01","02","03")],"07:00"),([d for d in _o if d[5:7] in ("04","05","06","07","08","09")],"08:00")]:
    if not occ: continue
    add(title="Oudtshoorn parkrun"+(" (summer start 07:00)" if tm=="07:00" else " (winter start 08:00)"),category="funrun",start_date=occ[0],end_date=occ[-1],occurrences=occ,
        recurrence=f"Every Saturday, {tm} ({'October-March' if tm=='07:00' else 'April-September'})",time=tm,town="Oudtshoorn",venue="Surval Boutique Olive Estate",
        venue_address="R328, Cango Caves / Buffelsdrift Road, Oudtshoorn",lat=-33.5345,lng=22.2343,geo_source="parkrun event map",price_from="Free (register once)",ticket_url="",
        source_url="https://www.parkrun.co.za/oudtshoorn/",source_name="parkrun",notes="Free weekly 5 km walk/run; starts 07:00 Oct-Mar and 08:00 Apr-Sep. No dogs. Register with parkrun once and bring your barcode.")
occ=_dates("2026-10-10",HORIZON,[SAT])
add(title="Scarab Village Craft Market",category="market",start_date=occ[0],end_date=occ[-1],occurrences=occ,recurrence="Every Saturday, 08:30-12:30",time="08:30-12:30",town="Sedgefield",venue="Scarab Village",
    price_from="",ticket_url="",source_url=GRC+"scarab-village-craft-market-from-all-year-every-saturday-till_event_op_view_id_453",source_name=_S_GRC,alt_sources=["https://scarabvillage.co.za/craft-market/",GRG],
    notes="Handmade crafts, demonstrations, kids' play area.")
add(title="Hermanus Country Market",category="market",start_date=occ[0],end_date=occ[-1],occurrences=occ,recurrence="Every Saturday, 09:00-13:00",time="09:00-13:00",town="Hermanus",venue="Hermanus Country Market",
    price_from="",ticket_url="",source_url=GRC+"hermanus-country-market-from-all-year-every-saturday-till_event_op_view_id_2087",source_name=_S_GRC,alt_sources=["https://hermanuscountrymarket.co.za/"],
    notes="Fresh produce, artisan food, crafts and live music. Child- and dog-friendly.")
add(title="Stilbaai Brugmark (Saturday market)",category="market",start_date=occ[0],end_date=occ[-1],occurrences=occ,recurrence="Every Saturday",time="",town="Still Bay",venue="Stilbaai Brugmark",
    price_from="",ticket_url="",source_url=GRG,source_name=_S_GRG,alt_sources=["https://www.facebook.com/stilbaaibrugmark"],notes="Weekly Saturday market. Times aren't listed; check the Facebook page.")
occ=_dates("2026-10-11",HORIZON,[SUN])
add(title="Milkwood Village Sunday Market",category="market",start_date=occ[0],end_date=occ[-1],occurrences=occ,recurrence="Every Sunday morning",time="Sunday mornings",town="Wilderness",venue="Milkwood Village",
    venue_address="Beacon Road, Wilderness",price_from="",ticket_url="",source_url="https://milkwoodvillage.co.za/",source_name="Milkwood Village (official site)",alt_sources=[GRG],
    notes="Craft market with live music and a kids' zone.")
occ=[d for d in _dates("2026-10-14",HORIZON,[WED]) if d[5:7] not in ("06","07","08")]
add(title="Mosaic Food Fare (Wednesday evenings)",category="market",start_date=occ[0],end_date=occ[-1],occurrences=occ,recurrence="Every Wednesday, 16:00-20:00 (September to May)",time="16:00-20:00",
    town="Sedgefield",venue="Mosaic Village & Outdoor Market",price_from="",ticket_url="",source_url=GRC+"mosaic-food-fare-from-all-year-every-wednesday-till_event_op_view_id_2739",source_name=_S_GRC,
    alt_sources=["http://mosaicmarket.co.za/welcome/",GRG],notes="International street food, live music and kids' activities. Runs September to May.")

# ---------------- Simola, Knysna (added 8 Oct 2026) ----------------
add(title="Simola Hillclimb 2027 (17th edition)",category="sport",start_date="2027-04-29",end_date="2027-05-02",
    time="Thu 29 Apr: car display at FanFest & parade; Fri 30 Apr: Classic Car Friday & King of the Hill display; Sat 1 - Sun 2 May: King of the Hill Shootout (from 09:05; prize-giving Sun 16:00)",
    town="Knysna",venue="Simola Hillclimb (Old Cape Road, Simola)",venue_address="Old Cape Road, Knysna (start line); FanFest at Hedge Street, Knysna",lat=-34.017299,lng=23.028515,geo_source="official site (start line)",
    price_from="R190",ticket_url="https://knysnaspeedfestival.howler.co.za/simolahillclimb2027",source_url="https://www.speedfestival.co.za/",source_name="Simola Hillclimb (official site)",
    alt_sources=["https://www.speedfestival.co.za/spectators/event-schedule/","https://www.speedfestival.co.za/spectators/ticket-information/","https://www.speedfestival.co.za/info/future-dates/"],
    notes="South Africa's premier hillclimb motorsport weekend. Adult general entry R190/day or R465 for 3 days (Tier 1, to 30 Nov); prices rise to R220 (Dec-Mar), R250 (from Apr) and R290 at the gate. Pensioners R190; children 12 and under free online. Le Mans VIP from R2,950. The schedule is provisional. Future dates: 27-30 Apr 2028.")
add(title="Christmas Pilates on the Simola helipad",category="community",start_date="2026-12-20",time="07:00-09:00",town="Knysna",venue="Simola Hotel, Country Club & Spa",
    venue_address="1 Old Cape Road, Simola, Knysna",price_from="",ticket_url="https://www.quicket.co.za/events/399557-christmas-pilates/",source_url="https://www.quicket.co.za/events/399557-christmas-pilates/",
    source_name="Quicket",notes="All-levels full-body Pilates flow led by Pure Posture Pilates on the hotel helipad overlooking the Knysna Heads.")

# ---------------- Film & outdoor cinema (added 8 Oct 2026) ----------------
add(title="Halloween @ Old Nick – open-air movie: Encanto",category="film",start_date="2026-10-31",time="Doors 16:00 (until 20:30)",town="Plettenberg Bay",venue="Old Nick Village",
    venue_address="N2, 3 km east of Plettenberg Bay",price_from="R100",ticket_url="https://www.quicket.co.za/events/394767-halloween-old-nick/",source_url="https://www.quicket.co.za/events/394767-halloween-old-nick/",
    source_name="Quicket",alt_sources=["https://openplanpictures.co.za/"],notes="Open Plan Pictures' 6th annual Halloween outdoor movie (Encanto, PG, 1h49). Dress up, trick-or-treat around the village, best-dressed competition for all ages, pop-up food market and a Nice Neighbour cash bar. R100 per person (R120 at the door).")
add(title="Out of Mined – documentary screening, Sedgefield",category="film",start_date="2026-10-11",time="19:00 (arrive from 18:30)",town="Sedgefield",venue="In Toto Retreat",
    venue_address="55 Jan van Riebeeck Street, The Island, Sedgefield",price_from="",ticket_url="https://www.quicket.co.za/events/401246-out-of-mined-sedgefield-screening/",
    source_url="https://www.quicket.co.za/events/401246-out-of-mined-sedgefield-screening/",source_name="Quicket",alt_sources=["https://intotoretreat.co.za/"],
    notes="Indoor screening of the award-winning 2026 West Coast mining documentary, followed by a short discussion. Hosted by In Our Nature, In Toto Retreat and Protect the West Coast NPC; 50% of ticket sales go to Protect the West Coast.")
# The Galileo Open Air Cinema 2026/27 season (15 Oct 2026 - 15 May 2027): every screening from thegalileo.co.za/movies (movie pages parsed into tools/galileo_2026_27.json).
import json as _json, os as _os, re
_GV={ # Galileo venue -> (venue name, town, address)
 "Kirstenbosch Garden":("Kirstenbosch National Botanical Garden","Cape Town","Rhodes Drive, Newlands, Cape Town"),
 "Battery Park, V&A Waterfront":("Battery Park, V&A Waterfront","Cape Town","Battery Park, V&A Waterfront, Cape Town"),
 "Central Park, Century City":("Central Park, Century City","Cape Town","Century City, Cape Town"),
 "Claremont Cricket Club":("Claremont Cricket Club","Cape Town","Claremont, Cape Town"),
 "German School (DSK)":("German International School Cape Town (DSK)","Cape Town","Tamboerskloof, Cape Town"),
 "Norval Foundation":("Norval Foundation","Cape Town","4 Steenberg Road, Tokai, Cape Town"),
 "Meerendal Wine Estate":("Meerendal Wine Estate","Cape Town","Meerendal, Durbanville, Cape Town"),
 "Zevenwacht Wine Estate":("Zevenwacht Wine Estate","Cape Town","Zevenwacht, Kuils River, Cape Town"),
 "Glenelly Estate":("Glenelly Estate","Stellenbosch","Glenelly Estate, Stellenbosch"),
 "Morgenhof Wine Estate":("Morgenhof Wine Estate","Stellenbosch","Morgenhof, Stellenbosch"),
 "Asara Wine Estate":("Asara Wine Estate","Stellenbosch","Asara, Stellenbosch"),
 "Blaauwklippen Wine Estate":("Blaauwklippen Wine Estate","Stellenbosch","Blaauwklippen, Stellenbosch"),
 "Jordan Wine Estate":("Jordan Wine Estate","Stellenbosch","Jordan Wine Estate, Stellenbosch"),
 "Nederburg Wine Farm":("Nederburg Wine Farm","Paarl","Nederburg, Paarl"),
 "Rhebokskloof Wine Estate":("Rhebokskloof Wine Estate","Paarl","Rhebokskloof, Paarl"),
 "Leopards Leap":("Leopard's Leap Family Vineyards","Franschhoek","Leopard's Leap, Franschhoek"),
 "Allée Bleue Wine Estate":("Allée Bleue Wine Estate","Franschhoek","Allée Bleue, Groot Drakenstein"),
 "Plaisir Wine Estate":("Plaisir Wine Estate","Franschhoek","Plaisir, Simondium"),
}
_GAL_TIX="https://www.webtickets.co.za/v2/event.aspx?itemid=1600185548"
for _m in _json.load(open(_os.path.join(_os.path.dirname(__file__),"galileo_2026_27.json"),encoding="utf-8")):
    _vn,_tw,_ad=_GV[_m["venue"]]
    _t=re.sub(r"\s+[–-]\s+(Kirstenbosch Garden|Kirstenbosch|Meerendal Wine Estate)$","",_m["title"]).replace(" at Meerendal","").replace(" at Kirstenbosch","")
    _ty=(_m["type"] or "PICNIC").upper()
    _tl=_t.lower()
    if _ty=="ROYALE": _pr="R350"
    elif "valentine" in _tl: _pr="R350"
    elif "christmas" in _tl: _pr="R225"
    elif _ty=="SPECIAL" or "easter" in _tl: _pr="R175"
    else: _pr="R155"
    _st=(_m["start"] or "").replace("h",":"); _dr=(_m["doors"] or "").replace("h",":")
    _age=_m["age"] if _m["age"] and not re.match(r"^\d\dh\d\d$",_m["age"]) else ""
    add(title=f"Galileo Open Air Cinema: {_t}",category="film",start_date=_m["iso"],time=(f"Doors {_dr}, movie {_st}" if _dr else f"Movie {_st}"),
        town=_tw,venue=_vn,venue_address=_ad,price_from=_pr,ticket_url=_GAL_TIX,source_url=f"https://thegalileo.co.za/movie/{_m['slug']}/",source_name="The Galileo Open Air Cinema (official site)",
        alt_sources=["https://thegalileo.co.za/movies/"],
        notes=("Galileo Royale (VIP). " if _ty=="ROYALE" else ("Galileo special show. " if _ty=="SPECIAL" else "Galileo picnic screening. "))+
              (f"Rated {_age}. " if _age else "")+(f"Runtime {_m['run']}. " if _m["run"] and _m["run"]!="TBC" else "")+
              "Open-air movie under the stars: bring a picnic (alcohol allowed) or buy from the food vendors and bar on site. Standard ticket R155 (R170 with backrest, R180 with backrest and blanket); specials and Royale cost more. Children under 4 free. Book on Webtickets (search the show date).")

# ---------------- Die Bush Lapa, Herold's Bay (added 8 Oct 2026) ----------------
add(title="Big Screen Bok Rugby at Die Bush Lapa",category="sport",start_date="2026-10-08",end_date="2026-11-21",time="Springbok match times",town="George",
    venue="Die Bush Lapa (Herold's Bay Eco Resort)",venue_address="Herold's Bay Eco Resort, Oubaai Road, Herold's Bay, George",price_from="",lat=-34.050556,lng=22.3975,geo_source="nominatim (Herolds Bay village)",ticket_url="",
    source_url="https://visitgeorge.co.za/event/big-screen-bok-rugby/",source_name="Visit George",
    notes="Springbok tests shown live on a big screen at the Bush Lapa (Visit George lists the series from 20 Jun to 21 Nov 2026). The listing gives no match dates, so check with the organiser (Byron Minnie, 079 404 5875) before going. Cash bar and meals at the venue.")

# ---------------- Cornerstone Creek (Hoekwil) & Cornerstone Lifestyle Centre (George), added 8 Oct 2026 ----------------
add(title="Date Night at Cornerstone Creek",category="restaurant",start_date="2026-10-09",time="18:00",town="Hoekwil",
    venue="Cornerstone Creek",venue_address="Cornerstone Creek, Hoekwil, Wilderness",price_from="R550 per couple",ticket_url="",
    source_url="https://www.toodoo.co.za/date-night-cornerstone-creek-hoekwil/",source_name="toodoo",
    notes="Candlelit dinner with music and dancing. R550 per couple covers a shared starter, a bottle of wine, a main each, a shared dessert and a surprise envelope. Bookings essential on WhatsApp 079 141 6151.")
add(title="C2C Harvest Ultra (multi-lap trail run, 6.7 km laps)",category="funrun",start_date="2026-10-17",time="15:00-22:00",town="George",
    venue="Cornerstone Lifestyle Centre",venue_address="The Cornerstone Lifestyle Centre, R404, Blanco, George",price_from="",ticket_url="https://racetoken.co.za/event_view.php?event_id=28",
    source_url="https://georgetrails.org.za/event/c2c-harvest-ultra/",source_name="George Trails",
    notes="Last-one-standing format on a 6.7 km loop, with a new lap starting every hour from 15:00. Pick 1 lap (Seed Dash), 3 (Sprout Challenge), 6 (Reap Quest) or 8 (Harvest Grind). Kids' 800 m Future Farmers Sprint at 20:00. Organised by Crank To Crown Cycles. The RaceToken entry page still said 'coming soon' on 8 Oct, so check there for entries and prices.")

# ---------------- Weekly refresh 12 Oct 2026 (Quicket / Howler / Visit Mossel Bay / toodoo) ----------------
add(title="An Evening With the Winemaker (Philip Jonker / Weltevrede)",category="restaurant",start_date="2026-10-15",time="18:00-22:00",town="Mossel Bay",
    venue="Market Café",venue_address="8 Market Street, Mossel Bay",price_from="R750",ticket_url="",
    source_url=MB+"an-evening-with-the-winemaker/",source_name="Visit Mossel Bay (tourism calendar)",
    notes="Philip Jonker (Weltevrede cellar master) hosts fine wine and a four-course dinner at Market Café. Limited to 20 seats; payment on reservation. Call 076 326 0963.")
add(title="Xtreme AutoFest 2026 (stance car festival)",category="sport",start_date="2026-10-24",time="10:00-22:00",town="Mossel Bay",
    venue="De Bakke",venue_address="De Bakke, Mossel Bay",price_from="R140",
    ticket_url="https://www.quicket.co.za/events/375143-xtreme-autofest-2026/",source_url="https://www.quicket.co.za/events/375143-xtreme-autofest-2026/",source_name="Quicket",
    notes="Annual stance festival by Xtreme Racing Crew: East vs West showcase of modified cars. From R140.",
    lat=-34.1748047,lng=22.1328487,geo_source="event page",_img="https://images.quicket.co.za/0920497_0.jpeg")
add(title="Move 4 a Cause – I Love Boobies charity wellness day",category="community",start_date="2026-10-24",time="08:00-13:00",town="George",
    venue="27 York Street",venue_address="27 York Street, Dormehls Drift, George",price_from="R50",
    ticket_url="https://www.quicket.co.za/events/396939-move-4-a-cause-fundraiser-for-i-love-boobies-charity-charity/",source_url="https://www.quicket.co.za/events/396939-move-4-a-cause-fundraiser-for-i-love-boobies-charity-charity/",source_name="Quicket",
    notes="Family fitness and wellness fundraiser for I Love Boobies Charity. Ticket types from about R50 (kids) to R280 on Quicket.",
    lat=-33.9677,lng=22.44818,geo_source="event page",_img="https://images.quicket.co.za/0995763_0.jpeg")
add(title="Zync: Halloween Edition (House & Amapiano)",category="concert",start_date="2026-10-30",time="19:00-23:00",town="George",
    venue="George Civic Centre",venue_address="71 York Street, George",price_from="R60",
    ticket_url="https://www.quicket.co.za/events/399385-zync/",source_url="https://www.quicket.co.za/events/399385-zync/",source_name="Quicket",
    notes="Halloween house and amapiano night at the Civic Centre. Quicket prices from about R60.",
    lat=-33.9610329,lng=22.4541473,geo_source="event page",_img="https://images.quicket.co.za/0993628_0.png")
add(title="Gerty Vertel (stand-up comedy)",category="arts",start_date="2026-10-31",time="19:00-22:00",town="Mossel Bay",
    venue="Bahia Bleu, Diaz Hotel",venue_address="1 Beach East Boulevard, Die Voor Bay, Mossel Bay",price_from="",
    ticket_url="https://www.quicket.co.za/events/389223-gerty-vertel-toer/",source_url="https://www.quicket.co.za/events/389223-gerty-vertel-toer/",source_name="Quicket",
    alt_sources=[MB+"gerty-vertel/"],
    notes="One-night Afrikaans stand-up comedy at Bahia Bleu. Food and drinks at the restaurant; table bookings via Malinda 072 878 6265.",
    lat=-34.15923,lng=22.1093616,geo_source="event page",_img="https://images.quicket.co.za/0971660_0.png")
add(title="Beach Volleyball Classic S2 (Plett)",category="sport",start_date="2026-11-01",time="08:30-16:30",town="Plettenberg Bay",
    venue="Central Beach",venue_address="Central Beach, Plettenberg Bay",price_from="",
    ticket_url="https://www.quicket.co.za/events/401838-beach-volleyball-classic-s2/",source_url="https://www.quicket.co.za/events/401838-beach-volleyball-classic-s2/",source_name="Quicket",
    notes="Plett Volleyball Club (Flaming Gogos) beach volleyball classic on Central Beach.",
    lat=-34.0594368,lng=23.3782825,geo_source="event page")
add(title="The Little Mermaid – Tracy-Ann's School of Ballet (10th anniversary)",category="arts",start_date="2026-11-05",time="18:30-20:30",town="Plettenberg Bay",
    venue="NG Church Hall, Marine Way",venue_address="Marine Way, Plettenberg Bay",price_from="R60",
    ticket_url="https://www.quicket.co.za/events/399196-the-little-mermaid/",source_url="https://www.quicket.co.za/events/399196-the-little-mermaid/",source_name="Quicket",
    notes="Tracy-Ann's School of Ballet 10th-anniversary production. Tickets from about R60 (scholars) / R100 (adults) on Quicket.",
    lat=-34.0516052,lng=23.3617344,geo_source="event page",_img="https://images.quicket.co.za/0993003_0.jpeg")
add(title="A Night of Comedy with Alan Committie – Plett",category="arts",start_date="2026-11-06",time="19:00-20:40",town="Plettenberg Bay",
    venue="The White House Theatre",venue_address="6 Crescent Street, Plettenberg Bay",price_from="R250",
    ticket_url="https://www.quicket.co.za/events/390260-a-night-of-comedy-with-alan-committie-plett/",source_url="https://www.quicket.co.za/events/390260-a-night-of-comedy-with-alan-committie-plett/",source_name="Quicket",
    notes="Alan Committie's new stand-up show for one night in Plett (separate from the Knysna date). From R250.",
    lat=-34.0545731,lng=23.3712749,geo_source="event page",_img="https://images.quicket.co.za/0965001_0.png")
add(title="INSPIRED – UDS dance showcase",category="arts",start_date="2026-11-06",time="18:00-20:00",town="Knysna",
    venue="Knysna Primary",venue_address="7 Long Street, Knysna",price_from="R120",
    ticket_url="https://www.quicket.co.za/events/383515-inspired/",source_url="https://www.quicket.co.za/events/383515-inspired/",source_name="Quicket",
    notes="Dance showcase by UDS dancers. From R120.",
    lat=-34.038475,lng=23.04872,geo_source="event page")
add(title="Grootbrakstories (evening stories & music)",category="arts",start_date="2026-11-07",time="18:00-20:00",town="Groot Brak",
    venue="NG Kerk Groot-Brakrivier (kerksaal)",venue_address="Langstraat, Bergsig, Groot Brak",price_from="",
    ticket_url="https://www.quicket.co.za/events/334605-grootbrakstories/",source_url="https://www.quicket.co.za/events/334605-grootbrakstories/",source_name="Quicket",
    alt_sources=[MB+"grootbrak-boekeblaf-groot-brak-stories/"],
    notes="Evening of contrast stories and original music with Daniël Lötter, Sidney Gilroy and poet Lluyle Arendse, following the daytime Grootbrak Boekeblaf.",
    lat=-34.04631,lng=22.2167,geo_source="event page",_img="https://images.quicket.co.za/0984711_0.png")
add(title="Mermaid Ball 2026",category="community",start_date="2026-11-13",time="18:00",town="Plettenberg Bay",
    venue="The Lookout",venue_address="Hill Street, Lookout Beach, Plettenberg Bay",price_from="R500",
    ticket_url="https://www.quicket.co.za/events/396024-mermaid-ball-2026/",source_url="https://www.quicket.co.za/events/396024-mermaid-ball-2026/",source_name="Quicket",
    notes="Ocean-themed charity ball at The Lookout. From about R500 on Quicket.",
    lat=-34.05186,lng=23.377409,geo_source="event page",_img="https://images.quicket.co.za/0982287_0.jpeg")
add(title="OUTENIQUA 2026 – Coffee & Cars SA at Hartenbos seafront",category="sport",start_date="2026-11-14",time="10:00-16:00",town="Hartenbos",
    venue="Hartenbos Seafront (ATKV Hartenbos)",venue_address="Hartenbos Seafront / ATKV Hartenbos, Majuba Avenue, Hartenbos",price_from="R100",
    ticket_url="https://app.theluckygarage.co.za/event?id=9",source_url="https://www.toodoo.co.za/outeniqua-2026-hartenbos/",source_name="toodoo",
    alt_sources=[MB+"outeniqua-2026/"],
    notes="Coffee & Cars SA automotive day: cars, motorcycles, food vendors, music and family entertainment by the sea. Hosted by ATKV-Hartenbos. Adult tickets R100 on toodoo / The Lucky Garage.")
add(title="The Reef After Dark – Reef Playschool annual fundraiser",category="community",start_date="2026-11-14",time="18:30-23:00",town="Plettenberg Bay",
    venue="Club Haus Plett",venue_address="Goose Valley Golf Estate, Plettenberg Bay",price_from="R450",
    ticket_url="https://www.quicket.co.za/events/396051-the-reef-after-dark-reef-annual-fundraiser-2026/",source_url="https://www.quicket.co.za/events/396051-the-reef-after-dark-reef-annual-fundraiser-2026/",source_name="Quicket",
    notes="The Reef Playschool's annual fundraiser evening (Making Waves Together). From R450.",
    lat=-34.02621,lng=23.3811817,geo_source="event page",_img="https://images.quicket.co.za/0995471_0.jpeg")
add(title="Bubbles, Burlesque & Brunch",category="arts",start_date="2026-11-14",time="11:00-14:00",town="George",
    venue="Meade Café",venue_address="91 Meade Street, George",price_from="",
    ticket_url="https://www.quicket.co.za/events/400721-bubbles-burlesque-brunch/",source_url="https://www.quicket.co.za/events/400721-bubbles-burlesque-brunch/",source_name="Quicket",
    notes="BB Productions ZA brunch and burlesque show at Meade Café.",
    lat=-33.9625168,lng=22.4576931,geo_source="event page",_img="https://images.quicket.co.za/0998014_0.png")
add(title="George Sixes 2026 (multi-sport weekend)",category="sport",start_date="2026-11-27",end_date="2026-11-29",time="From 10:00",town="George",
    venue="Venues across George",venue_address="George",price_from="R300",
    ticket_url="https://sixes.howler.co.za/georgesixes26",source_url="https://sixes.howler.co.za/georgesixes26",source_name="Howler",
    notes="Garden Route leg of the Sixes Festival: cricket, golf, padel and hockey across George. Team entries from about R300; entries close 26 Nov 2026.")
add(title="Surfers Ball 2026",category="community",start_date="2026-12-04",time="17:30-23:30",town="Plettenberg Bay",
    venue="Central Beach",venue_address="Central Beach, Plettenberg Bay",price_from="R200",
    ticket_url="https://www.quicket.co.za/events/402227-surfers-ball-2026/",source_url="https://www.quicket.co.za/events/402227-surfers-ball-2026/",source_name="Quicket",
    notes="Charity Surfers Ball on Central Beach: entertainment, food and music. From about R200.",
    lat=-34.0594368,lng=23.3782825,geo_source="event page",_img="https://images.quicket.co.za/1002484_0.png")
add(title="Summer Splash Party",category="concert",start_date="2026-12-19",time="14:00-23:00",town="George",
    venue="Heidedal Primary School",venue_address="Borcherds, George",price_from="R100",
    ticket_url="https://www.quicket.co.za/events/402295-summer-splash-party/",source_url="https://www.quicket.co.za/events/402295-summer-splash-party/",source_name="Quicket",
    notes="EDS Entertainment DJ and content-creator day party (Chubby Zizza, MR Moody and Western Cape DJs). From about R100.",
    lat=-33.9899178,lng=22.4699154,geo_source="event page",_img="https://images.quicket.co.za/1002796_0.png")
add(title="NEON DREAMS & BYRNE live in Knysna (Dreaming Out Loud)",category="concert",start_date="2026-12-21",time="19:00-21:30",town="Knysna",
    venue="Blend Country Restaurant & Pub",venue_address="George Rex Drive, Knysna",price_from="R160",
    ticket_url="https://www.quicket.co.za/events/402210-neon-dreams-byrne-live-in-knysna/",source_url="https://www.quicket.co.za/events/402210-neon-dreams-byrne-live-in-knysna/",source_name="Quicket",
    notes="Dreaming Out Loud festival night with Neon Dreams and Byrne. Quicket from about R160.",
    lat=-34.0629959,lng=23.0711117,geo_source="event page",_img="https://images.quicket.co.za/1002421_0.jpeg")
add(title="SummerDAZE",category="festival",start_date="2026-12-27",time="10:00",town="George",
    venue="Pacaltsdorp Sportgronde",venue_address="66 Olympic Street, Pacaltsdorp, George",price_from="R150",
    ticket_url="https://www.quicket.co.za/events/395651-summerdaze/",source_url="https://www.quicket.co.za/events/395651-summerdaze/",source_name="Quicket",
    notes="DT Entertainment & Social Entertainment day of live hits and entertainment at Pacaltsdorp Sportgronde. From about R150.",
    lat=-34.0125275,lng=22.44715,geo_source="event page",_img="https://images.quicket.co.za/0999066_0.jpeg")

# ---------------- Venue watchlist check 12 Oct 2026 (venue sites, Quicket, Webtickets, iTickets, tourism pages, George Herald) ----------------
add(title="Electro Warm-Up Party (psytrance & techno, 11 DJs)",category="concert",start_date="2026-10-17",time="From 18:00",town="Wilderness",
    venue="Wildfarm Backpackers",venue_address="Whites Road, Wilderness Heights, Hoekwil",price_from="R100",
    ticket_url="https://www.quicket.co.za/events/401190-electro-warm-up-party/",source_url="https://www.quicket.co.za/events/401190-electro-warm-up-party/",source_name="Quicket",
    notes="Warm-up party for the Electro Music Festival: psytrance, techno and electronic sets from 11 DJs. R100 online, R150 at the door.",
    lat=-33.9882851,lng=22.5991135,geo_source="event page",_img="https://images.quicket.co.za/0999560_0.jpeg")
add(title="Electro Music Festival 2026",category="festival",start_date="2026-11-06",end_date="2026-11-08",time="Fri 13:00 – Sun 18:00",town="Ladismith",
    venue="Karoo 62 Escape",venue_address="R62, Ladismith",price_from="R400",
    ticket_url="https://www.quicket.co.za/events/367031-electro-music-festival-2026/",source_url="https://www.quicket.co.za/events/367031-electro-music-festival-2026/",source_name="Quicket",
    notes="Off-grid electronic music festival on Route 62: dancefloors by the pool, fire performances and drumming. Cheapest tickets still on sale from R400 (the R350 tiers are sold out).",
    lat=-33.5247841,lng=21.3540459,geo_source="event page",_img="https://images.quicket.co.za/0910491_0.jpeg")
add(title="Glaskas: 20 years – live at Drie Ankers, Stilbaai",category="concert",start_date="2026-12-29",time="Doors 18:30, show 20:00",town="Still Bay",
    venue="Drie Ankers",venue_address="67 Bessie Street, Still Bay West",price_from="R200",
    ticket_url="https://www.quicket.co.za/events/401624-glaskas-drie-ankers-stilbaai/",source_url="https://www.quicket.co.za/events/401624-glaskas-drie-ankers-stilbaai/",source_name="Quicket",
    notes="Glaskas' 20th-anniversary December coast tour: MK-era songs and new material. Tickets R200.",
    lat=-34.3840179,lng=21.4043579,geo_source="event page",_img="https://images.quicket.co.za/1001234_0.png")
add(title="High Tea for Seven Passes Initiative (afterschool programme fundraiser)",category="community",start_date="2026-10-31",time="11:00-13:00",town="Wilderness",
    venue="Dumbleton Crescent",venue_address="Dumbleton Crescent, Wilderness",price_from="R350",
    ticket_url="https://www.quicket.co.za/events/324766-high-tea/",source_url="https://www.quicket.co.za/events/324766-high-tea/",source_name="Quicket",
    notes="Charity high tea raising R100,000 for the Seven Passes Initiative's afterschool programme. Tickets R350.",
    lat=-33.9968567,lng=22.6023388,geo_source="event page")
add(title="Daylight Robbery! Flowers' defences against nectar robbers (talk by Dr Anina Coetzee)",category="nature",start_date="2026-10-14",time="16:00-17:00",town="George",
    venue="Nelson Mandela University George Campus",venue_address="Madiba Road, Glenwood, George",price_from="R80",
    ticket_url="https://www.quicket.co.za/events/399941-daylight-robbery-flowers-defenses-against-nectar-robbers/",source_url="https://www.quicket.co.za/events/399941-daylight-robbery-flowers-defenses-against-nectar-robbers/",source_name="Quicket",
    notes="Public talk on pollination and nectar robbers by NMU's pollination specialist (Department of Conservation Management). R80.",
    lat=-33.96075,lng=22.5347443,geo_source="event page",_img="https://images.quicket.co.za/0997234_0.jpeg")
add(title="Jak de Priester – Punt in die Wind",category="concert",start_date="2026-12-22",time="20:00",town="Mossel Bay",
    venue="Mossel Bay Stadsaal (Town Hall)",venue_address="101 Marsh Street, Mossel Bay",price_from="R250",
    ticket_url="https://itickets.co.za/events/486214",source_url="https://itickets.co.za/events/486214",source_name="iTickets",alt_sources=["https://visitmosselbay.co.za/event/jak-de-priester-punt-in-die-wind-kunstefees/"],
    notes="Part of Punt in die Wind Kunste-Week. Moved: on 14 Dec 2026 iTickets lists Tue 22 Dec 2026 at 20:00 (earlier 26 Dec 11:00), matching the Visit Mossel Bay programme.")
add(title="Wouter Basson Story Evening (SASFA Footprint)",category="arts",start_date="2026-10-23",time="Doors 18:00, start 18:30",town="Mossel Bay",
    venue="Diaz Hotel and Resort",venue_address="1 Beach East Boulevard, Die Voor Bay, Mossel Bay",price_from="R320",
    ticket_url="https://itickets.co.za/events/487146",source_url="https://itickets.co.za/events/487146",source_name="iTickets",
    notes="Story evening organised by SASFA Footprint; optional donations go to the care of Special Forces veterans. Reserved seats R320.")
add(title="Deep Intentions – Halloween",category="concert",start_date="2026-10-31",time="From 20:00",town="Knysna",
    venue="34 Waenhout – Live Venue",venue_address="",price_from="",
    ticket_url="",source_url="https://34waenhout.co.za/upcoming-events/",source_name="34 Waenhout (official site)",
    notes="Halloween edition of the Deep Intentions show series. The venue says 'Tickets open soon'.")
add(title="ICONS Cup South Africa 2026 (celebrity golf match play)",category="sport",start_date="2026-12-11",end_date="2026-12-13",time="",town="George",
    venue="The Links at Fancourt",venue_address="The Links, Fancourt, George",price_from="R599",
    ticket_url="https://tickets.icons-series.com/event/icons-cup-south-africa-2026-early-bird-sdoe0g",source_url="https://tickets.icons-series.com/event/icons-cup-south-africa-2026-early-bird-sdoe0g",source_name="Icons Series (Ticketpro)",
    notes="South Africa (captain Ernie Els) vs the World (captain José María Olazábal): 10-hole match play over three days with sporting icons such as AB de Villiers, Jacques Kallis, Brian Lara and John Terry. Early-bird general admission R599 Fri, R799 Sat/Sun, R1,999 for the 3-day pass; up to 3 children under 16 free per paying adult.")
add(title="Demi Lee Moore @ Bush Lapa",category="concert",start_date="2026-11-14",time="Doors 18:00, programme 19:00, main act 21:00",town="George",
    venue="Die Bush Lapa (Herold's Bay Eco Resort)",venue_address="Herold's Bay Eco Resort, Oubaai Road, Herold's Bay, George",price_from="R250",
    ticket_url="https://www.webtickets.co.za/v2/event.aspx?itemid=1602768044",source_url="https://www.webtickets.co.za/v2/event.aspx?itemid=1602768044",source_name="Webtickets",
    notes="Family-friendly concert venue: meals and cash bar, benches at numbered tables, no own food or drinks. From R250.")
add(title="Seeff Tour de Plett 2026 (MTB: 55 / 40 / 25 km)",category="sport",start_date="2026-10-17",time="",town="The Crags",
    venue="Tafika Farm",venue_address="Tafika Farm, The Crags, Plettenberg Bay",price_from="",
    ticket_url="https://www.tourdeplett.com/",source_url="https://www.plett-tourism.co.za/events/seeff-tour-de-plett-2026/",source_name="Plett Tourism",
    alt_sources=["https://www.tourdeplett.com/"],
    notes="Mountain-bike race on new plantation routes (MTO) at Tafika Farm, with food and refreshments for families. Organised by Muddy Foot Adventures (082 925 7885).")
occ=["2026-10-17","2026-11-21","2026-12-12"]
add(title="ProDive Reef Clean-Up (divers clear fishing gear from the reef)",category="nature",start_date=occ[0],end_date=occ[-1],occurrences=occ,recurrence="Monthly: 17 Oct, 21 Nov, 12 Dec 2026, 09:00-11:00",
    time="09:00-11:00",town="Plettenberg Bay",venue="ProDive Shop, Beacon Isle Resort",venue_address="Beacon Island Crescent, Plettenberg Bay",price_from="Free",
    ticket_url="",source_url="https://www.plett-tourism.co.za/events/prodive-reef-clean-ups/",source_name="Plett Tourism",
    notes="Qualified divers help clear abandoned fishing gear from the house reefs in front of the dive centre. Non-divers can book ProDive's 1-day scuba course. Contact info@prodiveplett.co.za, 044 533 1158.")
add(title="SAM Fashion Show (SAM Charity Shop fundraiser)",category="community",start_date="2026-10-31",time="15:00",town="Knysna",
    venue="Belvedere Estates",venue_address="Belvedere Estates, Knysna",price_from="",
    ticket_url="",source_url="https://www.visitknysna.co.za/whats-on/events/sam-fashion-show-2/",source_name="Visit Knysna",
    notes="Charity fashion show with 'legendary outfits' by SAM Charity Shop; more details to follow on its page. Contact 079 526 5064, samcharity72@gmail.com.")
# Cape Town
add(title="Christmas Day Lunch at The Commodore Hotel (V&A Waterfront)",category="festive",start_date="2026-12-25",time="12:30-15:00",town="Cape Town",
    venue="The Commodore Hotel",venue_address="Portswood Road, V&A Waterfront, Cape Town",price_from="R895",
    ticket_url="https://www.legacyhotels.co.za/commodore-hotel/christmas-lunch",source_url="https://www.legacyhotels.co.za/commodore-hotel/christmas-lunch",source_name="The Commodore Hotel (Legacy Hotels)",
    notes="Three-course Christmas buffet lunch with live entertainment, kids' activities and a visit from Santa. R895 per adult, R350 per child under 12. Bookings essential.")
for _d,_t,_ven,_addr,_town,_pr in [("2026-11-27","19:30","St George's Cathedral","Wale Street, Cape Town City Centre","Cape Town","R150"),
    ("2026-12-05","15:00","Hugo Lambrechts Music Centre","Parow, Cape Town","Cape Town","R170"),
    ("2026-12-06","16:00","Endler Hall","Stellenbosch University Konservatorium, Stellenbosch","Stellenbosch","R170")]:
    add(title="Tygerberg Children's Choir Christmas Concert",category="concert",start_date=_d,time=_t,town=_town,venue=_ven,venue_address=_addr,price_from=_pr,
        ticket_url="https://www.webtickets.co.za/v2/event.aspx?itemid=1603715355",source_url="https://www.webtickets.co.za/v2/event.aspx?itemid=1603715355",source_name="Webtickets",
        notes="Christmas concert series: choral classics and Christmas favourites (27 Nov St George's Cathedral, 5 Dec Hugo Lambrechts, 6 Dec Endler Hall).")
for _iid,_t,_d,_tm,_pr,_cat,_n in [("486983","Posduif","2026-10-30","20:30","R60","concert",""),
    ("486730","Robbie Wessels + Bokke vs Italië on the big screens","2026-11-07","20:30","R260","concert","Doors 12:00."),
    ("486740","Schwabie & Henru","2026-11-20","20:30","R100","concert",""),
    ("487351","Dewald Dippenaar & Justin Vega + Bokke vs Ierland on the big screens","2026-11-21","21:00","R80","concert","Doors 16:00, rugby 18:40, Dewald Dippenaar 21:00, club night with Justin Vega 22:00."),
    ("487609","Nádine","2026-12-03","20:30","R180","concert",""),
    ("487601","Early B","2026-12-10","20:30","R180","concert",""),
    ("487172","Jingle Ballz: Jou Vakansie-oorlewingsgids (Timothy Kieswetter comedy, Saturday)","2026-12-12","20:30","R260","arts","Once-off Afrikaans holiday comedy special."),
    ("487173","Jingle Ballz: Jou Vakansie-oorlewingsgids (Timothy Kieswetter comedy, Sunday)","2026-12-13","14:00","R260","arts","Once-off Afrikaans holiday comedy special.")]:
    add(title=_t+" – Heroes Live",category=_cat,start_date=_d,time=_tm,town="Cape Town",venue="Heroes Live",venue_address="Unit 1A, Cape Gate Corner, Nitida Avenue, Brackenfell",price_from=_pr,
        ticket_url="https://itickets.co.za/events/"+_iid,source_url="https://itickets.co.za/events/"+_iid,source_name="iTickets",notes=_n)
add(title="Jingle Ballz: Jou Vakansie-oorlewingsgids (Timothy Kieswetter comedy)",category="arts",start_date="2026-12-14",time="19:00",town="Cape Town",
    venue="Geronimo's Pub & Grill",venue_address="60 Fagan Street, Strand",price_from="R250",
    ticket_url="https://itickets.co.za/events/487099",source_url="https://itickets.co.za/events/487099",source_name="iTickets",
    notes="Afrikaans holiday comedy special. Doors 18:00.")
for _iid,_t,_d in [("485048","Kip Moore – Cape Town (Friday)","2026-10-23"),("485049","Kip Moore – Cape Town (Saturday)","2026-10-24")]:
    add(title=_t,category="concert",start_date=_d,time="16:00 (doors 15:00)",town="Cape Town",venue="Grand Arena, GrandWest",venue_address="1 Jakes Gerwel Drive, Acacia Park, Cape Town",price_from="R650",
        ticket_url="https://itickets.co.za/events/"+_iid,source_url="https://itickets.co.za/events/"+_iid,source_name="iTickets",notes="US country singer. Tickets R650-R1,450.")
add(title="The Michael Jackson HIStory Show",category="concert",start_date="2027-01-16",time="20:00",town="Cape Town",venue="Grand Arena, GrandWest",venue_address="1 Jakes Gerwel Drive, Acacia Park, Cape Town",price_from="R425",
    ticket_url="https://itickets.co.za/events/487145",source_url="https://itickets.co.za/events/487145",source_name="iTickets",notes="Michael Jackson tribute show. R425-R550.")

# ---------------- Weekly refresh 19 Oct 2026 (Quicket / Howler / Webtickets / Visit Mossel Bay / George Municipality calendar / On The Route / Visit Knysna) ----------------
QU19="https://www.quicket.co.za"
GMC="https://www.george.gov.za/wp-content/uploads/2026/09/George-Wilderness-Uniondale-Events-Calender-30-09-2026.pdf"
_S_GMC="George Municipality events calendar (30 Sep 2026)"
OTR15="https://www.ontheroute.co.za/your-garden-route-event-guide-15-october/"
def _q19(qid,path,img,lat,lng,**k):
    u=QU19+path
    k.setdefault("ticket_url",u); k.setdefault("source_url",u); k.setdefault("source_name","Quicket")
    add(lat=lat,lng=lng,geo_source="event page",_img="https://images.quicket.co.za/"+img,**k)
_q19(401594,"/events/401594-block-party-tasting/","1002644_0.png",-33.99506,22.5729332,
    title="Block Party Tasting – sundowner wine tasting at Wilderness Train Station",category="restaurant",start_date="2026-10-30",time="17:00-20:00",town="Wilderness",
    venue="Wilderness Train Station",venue_address="56 Sands Road, Wilderness",price_from="R85",
    notes="Sundowner wine tasting moving between GRAFT co-working, NAN deli and Peron at the old station, with Brand Republic wines. R85 online, R120 at the door.")
_q19(403617,"/events/403617-left-sleeve-surval-boutique-olive-estate/","1006600_0.png",-33.53481,22.2351875,
    title="Left Sleeve @ Surval Boutique Olive Estate (poetry & storytelling)",category="arts",start_date="2026-10-31",time="18:30-21:00",town="Oudtshoorn",
    venue="Surval Boutique Olive Estate",venue_address="R328 & Cango Caves Road, Oudtshoorn",price_from="R185",
    notes="An evening of poetry and storytelling at the olive estate. R185.")
_q19(402518,"/events/402518-sunset-jam/","1003231_0.png",-33.95049,23.4788761,
    title="Sunset Jam (The Jam) – DJ Lucy in the Wild",category="concert",start_date="2026-11-06",time="17:30-21:30",town="The Crags",
    venue="Private home, Askop Ridge Road",venue_address="Askop Ridge Road, The Crags, Plettenberg Bay",price_from="R220",
    notes="Sunset DJ set by Lucy in the Wild at a private home on Askop Ridge, with a Foodology bowl option. R220-R420.")
_q19(402868,"/events/402868-ancient-history-captured-in-the-caves-and-coastline-of-the-robberg-coastal-corr/","1004330_0.jpeg",-34.0450974,23.3613243,
    title="Ancient history in the caves and coastline of the Robberg Coastal Corridor (talk)",category="nature",start_date="2026-11-19",time="17:00",town="Plettenberg Bay",
    venue="Formosa Garden Village",venue_address="Ferdinand Street, Plettenberg Bay",price_from="R300",
    notes="Van Plettenberg Historical Society talk by Morkel Pienaar and Kei Heyns on the archaeology of the Robberg Coastal Corridor Protected Environment. R300.")
for _qid,_img,_d in [(402618,"1003473_0.png","2026-11-19"),(402621,"1003490_0.png","2026-11-20")]:
    _q19(_qid,f"/events/{_qid}-magda-louw-en-die-kar-se-sleutel/",_img,-34.1782074,22.13667,
        title="Magda Louw en die kar se sleutel (Desirè Gardner, Afrikaans comedy)",category="arts",start_date=_d,time="19:00",town="Mossel Bay",
        venue="The Stage Coach at Santos Express",venue_address="1 Munro Street, Mossel Bay",price_from="R180",
        notes="Afrikaans one-woman comedy by Desirè Gardner. Two nights, 19 and 20 November. R180.")
_q19(402460,"/events/402460-old-friends-with-guitars-percussion/","1003205_0.png",-34.0357323,23.2982254,
    title="Old Friends – Des Lindberg, Steve Newman & Eugene van Pletzen",category="concert",start_date="2026-11-22",time="12:00-13:30",town="Plettenberg Bay",
    venue="Bosky Dell Farm & Rose Garden",venue_address="N2, Plettenberg Bay",price_from="R200",
    notes="Guitars and percussion with three veteran SA musicians in the rose garden. R200.")
_q19(402997,"/events/402997-amira/","1004688_0.jpeg",-34.1241264,22.1130047,
    title="Amira Willighagen live in Hartenbos",category="concert",start_date="2026-12-04",time="19:00",town="Hartenbos",
    venue="NG Kerk Hartenbos",venue_address="4 Majuba Avenue, Hartenbos",price_from="R170",
    notes="Soprano Amira Willighagen in concert. R170.")
_q19(387742,"/events/387742-vine-voyage-knysna/","0994195_0.jpeg",-34.0486755,23.0535316,
    title="Vine & Voyage Knysna (boat-hop wine tasting, Thesen Island)",category="festival",start_date="2026-12-05",time="11:00-17:00",town="Knysna",
    venue="Thesen Island",venue_address="Thesen Island, Knysna",price_from="R800",
    notes="Travel by boat between private Thesen Island homes hosting wine-tasting stations. R800; no under-18s.")
_q19(402987,"/events/402987-ramkietjie/","1004644_0.jpeg",-34.1241264,22.1130047,
    title="Ramkietjie – Jannie du Toit (55 years, FAK songs)",category="concert",start_date="2026-12-17",time="19:00",town="Hartenbos",
    venue="NG Kerk Hartenbos",venue_address="4 Majuba Avenue, Hartenbos",price_from="R170",
    notes="Jannie du Toit celebrates 55 years on stage with FAK songs, with Johan Heystek (piano) and Rina Kruger (cello). R170.")
_q19(402991,"/events/402991-secret-sunrise-jolly-holiday-shake-up/","1004692_0.jpeg",-34.00522,23.03852,
    title="Secret Sunrise – Jolly Holiday Shake Up (silent headphone dance)",category="community",start_date="2026-12-19",time="06:30-07:30",town="Knysna",
    venue="Simola Hotel, Country Club & Spa",venue_address="1 Old Cape Road, Knysna",price_from="R100",
    notes="Hour-long guided headphone movement and dance session at sunrise, for all ages. R100-R180.")
_q19(402507,"/events/402507-groot-brak-festival/","1003217_0.jpeg",-34.03893,22.2042713,
    title="Groot Brak Festival (Brothers on Deck)",category="festival",start_date="2026-12-19",time="10:00-21:00",town="Groot Brak",
    venue="Groot-Brakrivier Secondary School",venue_address="Wolwedans, Great Brak River",price_from="R120",
    notes="Day festival with live music by Brothers on Deck and more. R120. (The Quicket description mentions 2027, but the listing date is 19 Dec 2026.)")
for _qid,_slug,_img,_d,_t,_town,_ven,_addr,_lat,_lng,_pr,_n in [
    (402648,"roan-ash-live-in-george","1003578_0.jpeg","2026-12-20","20:00","George","George Civic Centre","71 York Street, George",-33.9610329,22.4541473,"R200",""),
    (402624,"roan-ash-live-at-pinnacle-point","1003504_0.jpeg","2026-12-23","20:00","Mossel Bay","Pinnacle Point","1 Pinnacle Point Drive, Mossel Bay",-34.20326,22.0863876,"R290","Unplugged show."),
    (402609,"roan-ash-live-in-plettenberg-bay","1003455_0.jpeg","2026-12-26","20:00","Plettenberg Bay","Piesang Valley Community Hall","7 Green Point Avenue, Plettenberg Bay",-34.0628929,23.3660183,"R220","R220-R300.")]:
    _q19(_qid,f"/events/{_qid}-{_slug}/",_img,_lat,_lng,title=f"Roan Ash live in {_town}" if _town!="Mossel Bay" else "Roan Ash live at Pinnacle Point (unplugged)",
        category="concert",start_date=_d,time=_t,town=_town,venue=_ven,venue_address=_addr,price_from=_pr,notes=("Singer-songwriter Roan Ash on his December Garden Route run. "+_n).strip())
BLEND=dict(town="Knysna",venue="Blend Country Restaurant & Pub",venue_address="George Rex Drive, Knysna")
_q19(402602,"/events/402602-jesse-clegg-live-in-knysna/","1003436_0.jpeg",-34.0629959,23.0711117,
    title="Jesse Clegg live in Knysna",category="concert",start_date="2026-12-26",time="Gates 17:30, show 19:30",price_from="R300",notes="Phase-1 tickets R300.",**BLEND)
_q19(402846,"/events/402846-ross-learmonth-live-in-knysna/","1004232_0.jpeg",-34.0629959,23.0711117,
    title="Ross Learmonth live in Knysna",category="concert",start_date="2026-12-27",time="Gates 13:30, show 15:00",price_from="R280",notes="Phase-1 tickets R280.",**BLEND)
_q19(403834,"/events/403834-crimson-house-live-in-knysna/","1007196_0.jpeg",-34.0629959,23.0711117,
    title="Crimson House live in Knysna",category="concert",start_date="2026-12-28",time="Gates 18:00, show 19:30",price_from="R200",notes="Phase-1 tickets R200.",**BLEND)
_q19(402743,"/events/402743-tribute-to-neil-diamond-live-in-knysna/","1003858_0.jpeg",-34.00522,23.03852,
    title="Tribute to Neil Diamond live in Knysna (Johan Liebenberg – Solitary Man)",category="concert",start_date="2027-01-06",time="20:00",town="Knysna",
    venue="Simola Hotel, Country Club & Spa",venue_address="1 Old Cape Road, Knysna",price_from="R200",notes="Neil Diamond tribute by Johan Liebenberg. R200-R270.")
# Stilbaai (wider coast)
STABLES=dict(town="Still Bay",venue="The Stables Eatery & Bar",venue_address="220 Main Road, Still Bay East")
_q19(402821,"/events/402821-stilbaai-jongensfontein/","1004818_0.jpeg",-34.3975372,21.3258781,
    title="Joshua na die Reën – Stilbaai / Jongensfontein",category="concert",start_date="2026-12-22",time="Gates 18:00, show 19:00",town="Still Bay",
    venue="Jongensdal",venue_address="Groot-Jongensfontein",price_from="R50",notes="R50-R250.")
_q19(403440,"/events/403440-jan-blohm-stables-eatery-bar-stilbaai/","1006134_0.jpeg",-34.3514366,21.415163,
    title="Jan Blohm @ Stables Eatery & Bar, Stilbaai",category="concert",start_date="2026-12-26",time="18:00",price_from="R295",notes="R295.",**STABLES)
_q19(403420,"/events/403420-juan-boucher-stables-eatery-bar-stilbaai/","1006106_0.jpeg",-34.3514366,21.415163,
    title="Juan Boucher @ Stables Eatery & Bar, Stilbaai",category="concert",start_date="2026-12-27",time="18:00",price_from="R295",notes="R295.",**STABLES)
_q19(403580,"/events/403580-rooksein-live-by-drie-ankers-stilbaai/","1006506_0.jpeg",-34.38403,21.40435,
    title="Rooksein live by Drie Ankers, Stilbaai",category="concert",start_date="2026-12-28",time="Doors 18:30, show 20:00",town="Still Bay",
    venue="Drie Ankers (3 Ankers)",venue_address="67 Bessie Street, Still Bay West",price_from="R200",notes="R200.")
# Visit Mossel Bay calendar
_S_MB19="Visit Mossel Bay (tourism calendar)"
occ=["2026-10-23","2026-10-24","2026-10-30","2026-10-31"]
add(title="Mysteries, Mayhem, Crimes and Ghosts of Mossel Bay (evening walking tour)",category="arts",start_date=occ[0],end_date=occ[-1],occurrences=occ,
    recurrence="Friday & Saturday evenings (listed: 23, 24, 30, 31 Oct), 18:00",time="18:00",town="Mossel Bay",venue="Dias Museum (start)",venue_address="1 Market Street, Mossel Bay",
    price_from="",ticket_url="",source_url=MB+"mysteries-mayhem-crimes-and-ghosts-of-mossel-bay/",source_name=_S_MB19,alt_sources=[OTR15],
    notes="Guided evening walking tour through the town's darker side – old crimes, local legends and ghost stories – run by South Cape Promotions. Availability and weather dependent.")
add(title="Cheese & Wine Day Festival at Hart & Bosch Village",category="festival",start_date="2026-10-31",time="09:00-18:00",town="Hartenbos",
    venue="Hart & Bosch Village",venue_address="Hart & Bosch Village, R102, Hartenbos",price_from="",ticket_url="",
    source_url=MB+"cheese-wine-day-festival-hart-bosch-village/",source_name=_S_MB19,
    notes="Local winemakers, cheese producers and olive farmers, wine pairings and 'Wine on the Couch' conversations with Garden Route winemakers.")
add(title="Christmas Ornament Making (pottery workshop) at Mosselclay",category="arts",start_date="2026-11-14",time="10:00-12:00",town="Mossel Bay",
    venue="Mosselclay Pottery Studio",venue_address="52 Upper Cross Street, Mossel Bay",price_from="",ticket_url="",
    source_url=MB+"christmas-ornament-making/",source_name=_S_MB19,
    notes="Make and paint your own Christmas pottery decorations, some finished with 18ct gold lustre; ready for collection from 1 December.")
add(title="Koos Kombuis live at ReedValley",category="concert",start_date="2026-11-28",time="20:00",price_from="R200",source_url=MB+"koos-kombuis-live-at-reedvalley/",
    notes="Afrikaans singer-songwriter Koos Kombuis. R200; book via reedvalley.com/shows.",**RV)
add(title="CCR & Smokie tribute – Gareth James & Band live at ReedValley",category="concert",start_date="2026-12-30",time="20:00",price_from="R280",source_url=MB+"ccr-smokie-tribute-live-at-reedvalley/",
    notes="Creedence Clearwater Revival and Smokie tribute. From R280.",**RV)
occ=[d for d in _dates("2026-12-16","2027-01-03",range(7)) if d not in ("2026-12-25","2027-01-01")]
add(title="Atlantic Rail steam train trips, Hartenbos – Mossel Bay (December)",category="nature",start_date=occ[0],end_date=occ[-1],occurrences=occ,
    recurrence="Daily 16-24 Dec, 26-31 Dec, 2-3 Jan; departures 09:00 and 13:00",time="09:00 & 13:00",town="Hartenbos",
    venue="Hennies Hartenbos (old train station)",venue_address="Port Natal Avenue, Hartenbos",price_from="",ticket_url="https://www.atlantic-rail.co.za/",
    source_url=MB+"atlantic-rail-trips-this-december-2026/",source_name=_S_MB19,
    notes="Steam train with vintage coaches from Hartenbos to Mossel Bay and back, with about 1.5 hours at Santos Beach in between. Bookings at atlantic-rail.co.za or WhatsApp 082 268 6136.")
# Howler – Mossel Bay
add(title="Mega Club'26 – Mosselbaai (main season)",category="concert",start_date="2026-12-26",end_date="2027-01-01",time="20:00-02:00",town="Mossel Bay",
    venue="Langeberg Mall (underground parking lot)",venue_address="Langeberg Mall, Mossel Bay",price_from="R150",
    ticket_url="https://www.howler.co.za/megaclubsa26",source_url="https://www.howler.co.za/megaclubsa26",source_name="Howler",
    notes="18+ holiday club nights: 26 Dec Timo ODV & Biggy; 28 Dec Jack Parow; 29 Dec Early B & Cinimin; 30 Dec Loufi & Vimo; 31 Dec New Year's Eve with Van Pletzen, Locnville, Chunda Munki and Advent (closed 27 Dec). Nights from R150, week ticket R550.")
# Webtickets – Garden Route items without venue/geo in the harvest (or not in the harvest)
add(title="Juanita du Plessis @ Bush Lapa",category="concert",start_date="2026-11-06",time="18:00",town="George",
    venue="Die Bush Lapa (Herold's Bay Eco Resort)",venue_address="Herold's Bay Eco Resort, Oubaai Road, Herold's Bay, George",price_from="R250",
    ticket_url="https://www.webtickets.co.za/v2/event.aspx?itemid=1602767937",source_url="https://www.webtickets.co.za/v2/event.aspx?itemid=1602767937",source_name="Webtickets",
    alt_sources=[GMC],lat=-34.04120225,lng=22.39785457,geo_source="event page",_img="https://content.webtickets.co.za/heroldsbay/panel_Juanita%201_20260909_141232.jpg",
    notes="Family-friendly concert venue: meals and cash bar, no own food or drinks. R250.")
for _iid,_town,_d in [("1605088750","Mossel Bay","2026-12-19"),("1605089285","George","2026-12-20")]:
    _u="https://www.webtickets.co.za/v2/event.aspx?itemid="+_iid
    add(title=f"Dreaming Out Loud Festival 2026 ft Neon Dreams & Byrne – {_town}",category="concert",start_date=_d,time="Doors 16:00, show 18:00-21:00",town=_town,
        venue="",venue_address="",price_from="R190",ticket_url=_u,source_url=_u,source_name="Webtickets",
        notes="Canadian band Neon Dreams with Byrne on their South African summer coastal tour. R190-R300 excl. service fee. The venue is not yet published on Webtickets.")
# George Municipality events calendar (30 Sep 2026)
add(title="Bonnets Up Bring 'n Braai (Southern Cape Old Car Club)",category="community",start_date="2026-10-25",time="11:00",town="George",
    venue="Die BENZ",venue_address="",price_from="Free",ticket_url="",source_url=GMC,source_name=_S_GMC,notes="Classic-car bring-and-braai. Free. Contact 076 764 0897 (scocc.co.za).")
add(title="Algoa FM Big Walk for Cancer – George",category="funrun",start_date="2026-10-31",time="",town="George",
    venue="George Golf Club",venue_address="",price_from="R80",ticket_url="",source_url=GMC,source_name=_S_GMC,
    notes="Charity walk for cancer. R80-R450 per person. Info: algoafm.co.za, 086 097 0970.")
add(title="Hoekwil Open Gardens 2026",category="nature",start_date="2026-10-31",end_date="2026-11-01",time="09:00-16:00",town="Hoekwil",
    venue="Hoekwil Primary School (start)",venue_address="Hoekwil, Wilderness",price_from="R80",ticket_url="",source_url=GMC,source_name=_S_GMC,
    notes="Open-gardens weekend in Hoekwil. R80 per person. Contact 073 174 4186.")
add(title="SCAVA Visual Expressions Competition & Exhibition",category="arts",start_date="2026-11-13",end_date="2027-01-21",time="",town="George",
    venue="George Museum",venue_address="",price_from="",ticket_url="",source_url=GMC,source_name=_S_GMC,
    notes="Southern Cape visual art competition and exhibition. Contact 083 627 6757 (scava.co.za).")
occ=_dates("2026-12-04","2027-01-29",[4])
add(title="Milkwood Village Friday Night Market",category="market",start_date=occ[0],end_date=occ[-1],occurrences=occ,recurrence="Fridays, 1 Dec 2026 – 31 Jan 2027",
    time="",town="Wilderness",venue="Milkwood Village",venue_address="Milkwood Village, Wilderness",price_from="Free",ticket_url="",source_url=GMC,source_name=_S_GMC,
    notes="Holiday-season Friday night market. Free. Contact 064 582 1249.")
add(title="George Christmas Lights switch-on (George Lights Festival, Unity Park)",category="festival",start_date="2026-12-12",time="",town="George",
    venue="Unity Park",venue_address="York Street, George",price_from="Free",ticket_url="",source_url=GMC,source_name=_S_GMC,
    notes="George's festive lights switch-on, during the George Festival (12-16 Dec). Free. Contact 044 802 2000. Times to be announced.")
add(title="JakkalBerry Xtreme (gravel/MTB race, Redberry Farm to Jakkalsvlei)",category="sport",start_date="2026-12-12",time="",town="George",
    venue="Redberry Farm (start) to Jakkalsvlei Cellar, Herbertsdale",venue_address="Redberry Farm, George",price_from="",ticket_url="",source_url=GMC,source_name=_S_GMC,
    notes="Point-to-point gravel/MTB race by Chain Gang Events (071 678 7147).")
add(title="Carols by Candlelight at the Garden Route Botanical Garden",category="community",start_date="2026-12-18",time="",town="George",
    venue="Garden Route Botanical Garden",venue_address="",price_from="",ticket_url="",source_url=GMC,source_name=_S_GMC,
    notes="Carols evening at the botanical garden. Details still TBC on the municipal calendar; contact 044 874 1558 (botanicalgarden.org.za).")
add(title="Carne's Full Moon Beach Run (Sedgefield to Wilderness)",category="funrun",start_date="2026-12-23",time="",town="Wilderness",
    venue="Sedgefield Beach to Wilderness Beach",venue_address="",price_from="",ticket_url="",source_url=GMC,source_name=_S_GMC,
    notes="Full-moon beach run from Sedgefield to Wilderness by Chain Gang Events (071 678 7147).")
add(title="SA Road & ITT National Championships (road cycling)",category="sport",start_date="2027-02-03",end_date="2027-02-05",time="",town="George",
    venue="Cornerstone Lifestyle Centre",venue_address="",price_from="",ticket_url="",source_url=GMC,source_name=_S_GMC,
    notes="National road race and individual time-trial championships, by Crank To Crown Cycles & Events (082 929 2449).")
add(title="Multisure Rugby Summit & Festival 2027",category="sport",start_date="2027-02-05",end_date="2027-02-06",time="",town="George",
    venue="Outeniqua Park Rugby Stadium",venue_address="",price_from="",ticket_url="",source_url=GMC,source_name=_S_GMC,notes="Rugby summit and festival. Contact 083 627 6757.")
add(title="George Old Car Show 2027",category="community",start_date="2027-02-13",time="09:00-17:00",town="George",
    venue="Eden Technical High School",venue_address="",price_from="",ticket_url="",source_url=GMC,source_name=_S_GMC,
    notes="Southern Cape Old Car Club's annual classic-car show. Contact 076 764 0897 (scocc.co.za).")
add(title="Witfontein Enduro 2027",category="sport",start_date="2027-02-21",time="",town="George",
    venue="Outeniqua Nature Reserve & Garden Route Botanical Garden",venue_address="",price_from="",ticket_url="",source_url=GMC,source_name=_S_GMC,
    notes="Mountain-bike enduro on the Witfontein trails. Contact 072 147 3808 (wcenduro.co.za).")
# On The Route 15 Oct guide
add(title="Eden Triathlon League, Round One",category="sport",start_date="2026-10-25",time="07:00",town="Groot Brak",
    venue="Great Brak River",venue_address="",price_from="",ticket_url="",source_url=OTR15,source_name="On The Route (Garden Route event guide)",
    notes="Regional triathlon league season opener on the river: standard (1.5 km swim, 40 km bike, 10 km run), sprint and super-sprint distances.")
for _d,_t,_ven in [("2026-11-06","19:00","St Peter's Anglican Church"),("2026-11-07","11:00","Asado Restaurant")]:
    add(title="Frank Opperman: Reünie (Afrikaans one-man comedy)",category="arts",start_date=_d,time=_t,town="Plettenberg Bay",venue=_ven,venue_address="",price_from="R280",
        ticket_url="",source_url=OTR15,source_name="On The Route (Garden Route event guide)",
        notes="Dana Snyman's award-winning one-man comedy, with Frank Opperman playing a whole matric class at their reunion. Shows 6 Nov 19:00 (St Peter's) and 7 Nov 11:00 (Asado, childcare available). R280; tickets from Monique on 074 309 5795.")
# Alt sources / corrections on earlier entries
for _m in M:
    if _m.get("title","").startswith("Die Heilige Nag"): _m.setdefault("alt_sources",[]).append(QU19+"/events/403008-die-heilige-nag/")
    if _m.get("title","").startswith("Groove Ritual & Friends"): _m.setdefault("alt_sources",[]).append(MB+"groove-ritual-and-friends/")
    if _m.get("title")=="Hartenbos GrootFees: Alternatief is Groot" and not _m.get("ticket_url"): _m["ticket_url"]="https://itickets.co.za/events/486561"

# ---------------- Venue watchlist check 19 Oct 2026 (venue sites, Webtickets, iTickets, Visit George, Visit Knysna, George Herald, Facebook via Foodyas) ----------------
_VG="https://visitgeorge.co.za/events/"
add(title="Candy Crush – Ballare School of Ballet",category="arts",start_date="2026-11-13",end_date="2026-11-14",time="Fri 13 Nov 19:00; Sat 14 Nov 15:00 & 19:00",town="George",
    venue="The George Arts Theatre",venue_address="The George Arts Theatre, 125 York Street, George Central",lat=-33.956066,lng=22.457985,geo_source="venue (as other George Arts Theatre listings)",price_from="R100",
    ticket_url="https://www.webtickets.co.za/v2/event.aspx?itemid=1604135939",source_url="https://www.webtickets.co.za/v2/event.aspx?itemid=1604135939",source_name="Webtickets",
    alt_sources=[_VG],_img="https://content.webtickets.co.za/tgsa/panel_Candy%20Crush100000_20260929_143016.jpg",
    notes="Ballet school production by Ballare School of Ballet: three shows (Fri 19:00, Sat 15:00 and 19:00). Tickets R100-R150.")
add(title="Positive Strokes – Alfred Adriaan (Afrikaans comedy)",category="arts",start_date="2026-11-28",time="15:00 and 18:30",town="George",
    venue="The George Arts Theatre",venue_address="The George Arts Theatre, 125 York Street, George Central",lat=-33.956066,lng=22.457985,geo_source="venue (as other George Arts Theatre listings)",price_from="R200",
    ticket_url="https://www.webtickets.co.za/v2/event.aspx?itemid=1605333014",source_url="https://www.webtickets.co.za/v2/event.aspx?itemid=1605333014",source_name="Webtickets",
    _img="https://content.webtickets.co.za/alfredadriaan/panel_Positive%20Strokes%20Blank%20-%20JPG_20250618_112342.jpg",
    notes="Alfred Adriaan's new Afrikaans stand-up show about fatherhood, parenting and family (Misfit Media). Two shows, 15:00 and 18:30. 65 min, no under-13s, no refunds. R200.")
add(title="Dreaming Out Loud Festival 2026 ft Neon Dreams & Byrne – Cape St Francis",category="concert",start_date="2026-12-22",time="Doors 16:00, show 18:00-21:00",town="St Francis Bay",
    venue="",venue_address="",price_from="R190",
    ticket_url="https://www.webtickets.co.za/v2/event.aspx?itemid=1605089443",source_url="https://www.webtickets.co.za/v2/event.aspx?itemid=1605089443",source_name="Webtickets",
    _img="https://content.webtickets.co.za/cr8ifsweatshop/panel_WEBTICKET%201_20261009_083630.jpg",
    notes="Canadian band Neon Dreams with Byrne on their South African summer coastal tour, in Cape St Francis. All ages (under-10s free with an adult); no outside food or drinks. R190-R300 excl. service fee. The venue is not yet published on Webtickets.")
add(title="Francois Boyce – 5 Vroue en Ek – Heroes Live",category="concert",start_date="2026-10-25",time="14:00 (doors 12:00)",town="Cape Town",
    venue="Heroes Live",venue_address="Unit 1A, Cape Gate Corner, Nitida Avenue, Brackenfell",price_from="R100",
    ticket_url="https://itickets.co.za/events/486810",source_url="https://itickets.co.za/events/486810",source_name="iTickets",
    alt_sources=["https://www.heroeslive.net/buy-tickets"],_img="https://itickets.co.za/parts/eimages/486810.jpg",
    notes="Afrikaans Sunday show. Tables R100-R140 per person.")
add(title="Uncle George Party – Christmas evenings with Santa at Step Aside Farm",category="community",start_date="2026-12-04",end_date="2026-12-20",
    recurrence="Ten selected evenings between 4 and 20 Dec 2026, 17:00-21:00 (see the organiser's site for the nights)",
    time="17:00-21:00 (gates close for entry 18:30)",town="George",venue="Step Aside Farm",venue_address="Step Aside Farm, Blanco, George",price_from="R40",
    ticket_url="https://unclegeorgeparty.weebly.com/",source_url="https://visitgeorge.co.za/event/uncle-george-party-3/",source_name="Visit George",
    alt_sources=["https://www.toodoo.co.za/uncle-george-party-at-step-aside-farm/","https://unclegeorgeparty.weebly.com/"],
    _img="https://visitgeorge.co.za/wp-content/uploads/2026/10/489952025_10072616119417755_4012687904111905939_n.jpg",
    notes="Annual family Christmas evenings: Santa and the Fairy at the Magical Castle, a magician, marching band, Noddy and friends, carols, food and craft stalls; every guest gets an ice cream. Bring a wrapped, labelled gift (no bigger than a shoebox) for each child aged 0-10 for Santa to hand over. R40 per adult or child, R20 on opening night (4 Dec), babies under 1 free (toodoo). Bookings essential, by 31 October 2026. Supports the George Homeless Shelter and animal-welfare and food-relief groups. Contact 071 433 6961.")
add(title="Guns N' Roses Day Jol (Guns N Roses MCC Garden Route)",category="community",start_date="2026-11-21",time="12:00",town="George",
    venue="George Showgrounds",venue_address="George Skougronde, R102, Groeneweide Park, George",price_from="",
    ticket_url="",source_url="https://visitgeorge.co.za/event/guns-n-roses-day-jol/",source_name="Visit George",alt_sources=[_VG],
    _img="https://visitgeorge.co.za/wp-content/uploads/2026/10/845714751_29106098995743832_2470779725513318046_n.jpg",
    notes="Motorcycle club day: rock culture, motorcycling and music, with games, food stalls, a bar and competitions. Everyone welcome. Start time from the Visit George events list.")
add(title="Summer Solstice 26 @ Well-Being Sanctuary (10th anniversary gathering)",category="festival",start_date="2026-12-14",end_date="2026-12-23",time="From 14:00",town="Sedgefield",
    venue="Well-Being Sanctuary",venue_address="Well-Being Sanctuary, Hoogekraal Farm, Sedgefield",price_from="R299",
    ticket_url="",source_url="https://www.visitknysna.co.za/whats-on/events/summer-solstice-26-well-being-sanctuary/",source_name="Visit Knysna",
    alt_sources=["https://wellbeingsanctuary.co.za","https://mariettecarstens.com"],_img="https://www.visitknysna.co.za/wp-content/uploads/2025/12/SummerSolstice.jpg",
    notes="Family-friendly 10-day solstice camp: musicians, DJs and drummers, dance, rituals, yoga, breathwork, sound journeys and sweat lodges, plus a daily talent market and tree planting. No alcohol or drugs. Tickets R299-R4,299 (tribe loyalty tickets R899); glamping and yurts extra. Contact 066 256 8468, mcarstens121@gmail.com.")
_KG="https://www.foodyas.com/ZA/Mossel-Bay/149409200190899/Die-Kuiergat"
occ=_dates("2026-10-21","2026-12-30",[2])
add(title="Karaoke Wednesdays at Die Kuiergat",category="concert",start_date=occ[0],end_date=occ[-1],occurrences=occ,recurrence="Wednesdays from 19:00 (posted weekly on the venue's Facebook page)",
    time="19:00",town="Mossel Bay",venue="Die Kuiergat",venue_address="91 Marsh Street, Mossel Bay",price_from="",
    ticket_url="",source_url=_KG,source_name="Die Kuiergat (Facebook, via Foodyas)",
    notes="Weekly karaoke night with drink specials; kitchen closes at 20:00. Posted for 30 Sep, 7 Oct and 14 Oct 2026; later dates assume the weekly pattern continues, so check the venue's Facebook page. The venue also posts Sunday karaoke (11 Oct) and Friday DJ nights (DJ Wes). Phone +27 76 736 5778.")
occ=_dates("2026-10-22","2026-12-31",[3])
add(title="Bingo Night at Die Kuiergat (Thursdays)",category="community",start_date=occ[0],end_date=occ[-1],occurrences=occ,recurrence="Thursdays from 19:00 (posted weekly on the venue's Facebook page)",
    time="19:00",town="Mossel Bay",venue="Die Kuiergat",venue_address="91 Marsh Street, Mossel Bay",price_from="",
    ticket_url="",source_url=_KG,source_name="Die Kuiergat (Facebook, via Foodyas)",
    notes="Weekly pub bingo with drink specials; kitchen closes at 20:00. Posted for 1, 8 and 15 Oct 2026; later dates assume the weekly pattern continues, so check the venue's Facebook page. Phone +27 76 736 5778.")
# iTickets links/times for Punt in die Wind shows already listed from Visit Mossel Bay
_PIW={"Ouma & die Ou Koeie (Margit Meyer-Rödenbeck)":("486201","15:00"),"Mel die Storieverteller":("486205","20:00"),"Liewe Heksie (Margit Meyer-Rödenbeck)":("486203","10:00")}
for _m in M:
    _p=_PIW.get(_m.get("title"))
    if _p and _m.get("start_date","").startswith("2026-12"):
        _u="https://itickets.co.za/events/"+_p[0]
        if not _m.get("ticket_url"): _m["ticket_url"]=_u
        if _u not in _m.setdefault("alt_sources",[]): _m["alt_sources"].append(_u)
        if not _m.get("time"): _m["time"]=_p[1]
        if _m.get("venue","").startswith("Punt in die Wind venue"): _m["venue"]="Mossel Bay Stadsaal (Town Hall)"; _m["venue_address"]="101 Marsh Street, Mossel Bay"

# ---- Hot Huts mobile wood-fired beach saunas (added 25 Oct 2026) ----
# Weekly schedule read from the "site-content" data on https://hothuts.co.za/locations (Cape Town / St Francis pages).
# Garden Route spots (Santos Beach, Bollards Bay, Thornely Park) are listed there with NO schedule, so no events are added for them.
_HH_SRC="https://hothuts.co.za/locations"
_HH_BOOK="https://book.hothuts.co.za/"
_HH_DN={0:"Mon",1:"Tue",2:"Wed",3:"Thu",4:"Fri",5:"Sat",6:"Sun"}
for _t,_town,_ven,_addr,_lat,_lng,_sched,_page,_desc in [
    ("Camps Bay Tidal Pool","Cape Town","Camps Bay Tidal Pool","Parking lot opposite Camps Bay police station, Camps Bay",-33.9560797,18.3763327,{2:"06:20-11:00 & 16:00-19:00",3:"06:20-11:00 & 16:00-19:00",5:"07:00-12:00"},"https://hothuts.co.za/locations/cape-town","Located in the parking lot opposite the Camps Bay police station."),
    ("Saunders Rocks Tidal Pool","Cape Town","Saunders Rocks Tidal Pool","Queens Beach parking lot, Sea Point",-33.9229055,18.3771971,{0:"16:00-19:00",4:"07:00-11:00 & 16:00-19:00",6:"07:00-11:00 & 16:00-19:00"},"https://hothuts.co.za/locations/cape-town","Find the hut in the Queens Beach parking lot at Saunders Rocks."),
    ("Dalebrook Tidal Pool","Cape Town","Dalebrook Tidal Pool","Between Chardonnay Deli and Kalk Bay community centre, Kalk Bay",-34.1239203,18.4522392,{0:"06:00-10:00",2:"16:00-19:00",4:"06:00-11:00 & 16:00-19:00",6:"07:00-11:00 & 16:00-19:00"},"https://hothuts.co.za/locations/cape-town","Tucked in between Chardonnay Deli and the Kalk Bay community centre."),
    ("Long Beach, Simon's Town","Cape Town","Long Beach, Simon's Town","Long Beach, Simon's Town",-34.1877363,18.4256608,{5:"07:00-11:00 & 16:00-19:00",6:"07:00-12:00 & 16:00-19:00"},"https://hothuts.co.za/locations/cape-town","Walk out of the sauna straight into the ocean."),
    ("St James Tidal Pool","Cape Town","St James Tidal Pool","Parking lot of St James train station, St James",-34.1193466,18.4580157,{2:"06:00-10:00"},"https://hothuts.co.za/locations/cape-town","Find the hut in the parking lot of St James train station."),
    ("Granny's Pool (Bruce's Beauties)","St Francis Bay","Granny's Pool (Bruce's Beauties)","Granny's Pool, Bruce's Beauties, Cape St Francis",-34.1703632,24.8333472,{0:"07:00-11:00",2:"07:00-11:00",3:"07:00-11:00",4:"07:00-11:00",5:"07:00-11:00",6:"07:00-12:00"},"https://hothuts.co.za/sauna-st-francis-jbay/","Sauna at the iconic Bruce's Beauties surf spot."),
]:
    _o=_dates("2026-10-26","2027-02-28",list(_sched))
    _rec="Weekly: "+"; ".join("%s %s"%(_HH_DN[k],v) for k,v in sorted(_sched.items()))
    add(title="Hot Huts wood-fired beach sauna – %s"%_t,category="nature",start_date=_o[0],end_date=_o[-1],occurrences=_o,recurrence=_rec,time=_rec.replace("Weekly: ",""),
        town=_town,venue="Hot Huts @ "+_ven,venue_address=_addr,lat=_lat,lng=_lng,geo_source="Hot Huts site (spot pin)",price_from="",ticket_url=_HH_BOOK,
        source_url=_HH_SRC,source_name="Hot Huts (official site)",alt_sources=[_page],
        notes="Hot Huts mobile wood-fired sauna with cold ocean plunges; drop-in shared sessions, book a slot online. %s Weekly times as published on the Hot Huts site on 25 Oct 2026; sessions can change (weather, events), so check the booking portal before going."%_desc)

# ---------------- Weekly refresh 26 Oct 2026 ----------------
def _q26(qid,path,img,lat,lng,**k):
    u="https://www.quicket.co.za"+path
    k.setdefault("ticket_url",u); k.setdefault("source_url",u); k.setdefault("source_name","Quicket")
    add(lat=lat,lng=lng,geo_source="event page",_img="https://images.quicket.co.za/"+img,**k)
_BL26=dict(town="Knysna",venue="Blend Country Restaurant & Pub",venue_address="George Rex Drive, Knysna")
_q26(404029,"/events/404029-90s-retro-summer/","1008313_0.jpeg",-33.962986,22.4777737,
    title="90's Retro Summer (The 9pm Club)",category="concert",start_date="2026-11-04",time="18:00-21:00",town="George",
    venue="brϋ restobar",venue_address="3rd Street, George East, George",price_from="R150",notes="90s-themed evening hosted by The 9pm Club. R150.")
_q26(404033,"/events/404033-shades-sips/","1008326_0.jpeg",-34.016304,22.8062973,
    title="Shades & Sips (The 9pm Club)",category="concert",start_date="2026-11-11",time="18:00-21:00",town="Sedgefield",
    venue="VDM Bistro",venue_address="52 Main Service Road, Sedgefield",price_from="R150",notes="Evening social hosted by The 9pm Club. R150.")
_q26(400532,"/events/400532-george-open-gardens-2026/","1007974_0.jpeg",-33.9714279,22.4968739,
    title="George Open Gardens 2026",category="community",start_date="2026-11-07",time="09:00-16:00",town="George",
    venue="13 Glenwood Avenue",venue_address="13 Glenwood Avenue, Glenwood AH, George",price_from="R70",notes="Open gardens day in aid of BADISA. R70, kids free.")
_q26(388354,"/events/388354-la-bosca-sokkie-country-dance-2/","1006999_0.jpeg",-33.9641228,22.8738976,
    title="La Bosca Sokkie & Country Dance #2",category="concert",start_date="2026-11-14",time="19:00-23:00",town="Sedgefield",
    venue="La Bosca, Luna Verde Farm",venue_address="Barrington Road, Sedgefield",price_from="R80",notes="Sokkie and country dance evening. R80.")
_q26(404003,"/events/404003-radiate/","1007710_0.png",-34.03488,23.0470715,
    title="Radiate",category="concert",start_date="2026-11-21",time="16:30-23:00",town="Knysna",
    venue="The Node Knysna",venue_address="28 Main Road, Knysna",price_from="R170",notes="R170.")
for _d in ["2026-11-26","2026-11-27"]:
    _q26(402398,"/events/402398-the-language-of-dance/","1003019_0.png",-34.038475,23.04872,
        title="The Language of Dance – Sidwell Roman School of Ballet",category="arts",start_date=_d,time="18:30",town="Knysna",
        venue="Knysna Primary School",venue_address="7 Long Street, Knysna",price_from="R120",notes="Ballet school year-end show (26 & 27 Nov). R120.")
_q26(404910,"/events/404910-down-by-the-riverside/","1010367_0.jpeg",-34.0033455,23.3979874,
    title="Down by the Riverside – The CollectiV",category="concert",start_date="2026-11-29",time="13:30-16:00",town="Plettenberg Bay",
    venue="Riverside Restaurant",venue_address="Keurbooms River bridge, N2, Plettenberg Bay",price_from="R160",notes="Afternoon live music by The CollectiV. R160.")
_q26(403885,"/events/403885-connect-2026/","1009502_0.jpeg",-34.148056,22.1016254,
    title="WiW Connect 2026 with Ruve Erasmus",category="community",start_date="2026-11-29",time="18:00",town="Mossel Bay",
    venue="Woord in Waarheid Kerk",venue_address="18 Parson Lane, Langeberg Park, Mossel Bay",price_from="R50",notes="Church worship evening with Ruve Erasmus. R50.")
_q26(403238,"/events/403238-brfc-old-school-sunday/","1005482_0.jpeg",-33.6015968,22.230793,
    title="BRFC Old School Sunday",category="concert",start_date="2026-12-13",time="12:00-21:00",town="Oudtshoorn",
    venue="Bridgeton Sports Ground",venue_address="Zebra Road, Bridgeton, Oudtshoorn",price_from="R20",notes="Old-school music Sunday at the rugby club grounds. R20.")
_q26(404482,"/events/404482-jingle-ballz-with-timothy-kieswetter/","1009128_0.jpeg",-34.15909,22.1093884,
    title="Jingle Ballz with Timothy Kieswetter (Christmas comedy)",category="arts",start_date="2026-12-15",time="18:00",town="Mossel Bay",
    venue="Diaz Hotel & Resort – Pero Diaz Hall",venue_address="1 Beach East Boulevard, Mossel Bay",price_from="R250",notes="Afrikaans Christmas comedy show. R250 pp or R2000 for a table of 10.")
_q26(404664,"/events/404664-secret-sunset-silent-disco-wilderness-common/","1009641_0.jpeg",-33.99268,22.5786152,
    title="Secret Sunset – silent disco on Wilderness Common",category="concert",start_date="2026-12-16",time="18:30-20:00",town="Wilderness",
    venue="Wilderness Common",venue_address="Wilderness",price_from="Free–R180",notes="Sunset silent disco.")
_q26(405188,"/events/405188-arno-carstens-trio-live-in-knysna/","1010992_0.jpeg",-34.0629959,23.0711117,
    title="Arno Carstens Trio live in Knysna",category="concert",start_date="2026-12-18",time="15:00 (gates 13:30)",price_from="R180",notes="Kids R150.",**_BL26)
_q26(404281,"/events/404281-hoekwil-cornerstone-creek/","1008566_0.jpeg",-33.9748955,22.619873,
    title="Joshua na die Reën – Cornerstone Creek, Hoekwil",category="concert",start_date="2026-12-19",time="Gates 17:00, show 19:00",town="Hoekwil",
    venue="Cornerstone Creek Restaurant",venue_address="Hoekwil Road, Hoekwil",price_from="R150",notes="R150–R250.")
_q26(402608,"/events/402608-will-linley-live-in-knysna/","1010514_0.jpeg",-34.0629959,23.0711117,
    title="Will Linley live in Knysna",category="concert",start_date="2026-12-20",time="15:00",price_from="R220",notes="Kids R180.",**_BL26)
_q26(404573,"/events/404573-dazzle-last-dance/","1009417_0.jpeg",-34.0594368,23.3782825,
    title="Dazzle Last Dance – Secret Sunrise silent disco, Plett",category="concert",start_date="2026-12-29",time="06:30-07:30",town="Plettenberg Bay",
    venue="Central Beach (beach TBC)",venue_address="Central Beach, Plettenberg Bay",price_from="Free–R180",notes="Sunrise silent-disco dance session; exact beach to be confirmed by organiser.")
_q26(404770,"/events/404770-natures-valley-secret-sunset-silent-disco-u15-only/","1009905_0.jpeg",-33.9805145,23.566555,
    title="Nature's Valley Secret Sunset – kids' silent disco (under 15)",category="concert",start_date="2026-12-29",time="18:30-19:30",town="Nature's Valley",
    venue="Nature's Valley Lagoon",venue_address="Nature's Valley",price_from="Free–R120",notes="Silent disco for under-15s only.")
_q26(404896,"/events/404896-wonderboom-and-boo-live-in-knysna/","1010302_0.jpeg",-34.0629959,23.0711117,
    title="Wonderboom and BOO! live in Knysna",category="concert",start_date="2026-12-30",time="19:00 (gates 17:00)",price_from="R230",notes="Kids R150.",**_BL26)
_q26(404948,"/events/404948-watershed-live-in-knysna/","1010482_0.jpeg",-34.0629959,23.0711117,
    title="Watershed live in Knysna",category="concert",start_date="2027-01-02",time="19:30 (gates 17:30)",price_from="R280",notes="Kids R160.",**_BL26)
_q26(382705,"/events/382705-gls-2026-knysna/","0941486_0.png",None,None,
    title="Global Leadership Summit 2026 (videocast) – Freedom Church Knysna",category="community",start_date="2026-11-07",time="08:30-16:30",town="Knysna",
    venue="Freedom Church Knysna",venue_address="Knysna",price_from="R200",alt_sources=["https://www.visitknysna.co.za/whats-on/events/global-leadership-summit-2026/"],
    notes="Full day of leadership talks via videocast; refreshments and lunch included. R200–R550.")
add(title="The Inspired Dance Show – Uné's Dance Studio Knysna",category="arts",start_date="2026-11-06",end_date="2026-11-07",time="Fri 18:00, Sat 15:00",town="Knysna",
    venue="Knysna Primary School Hall",venue_address="Long Street, Knysna",price_from="R120",ticket_url="https://www.quicket.co.za/events/383515-inspired/",
    source_url="https://www.visitknysna.co.za/whats-on/events/inspired-dance-show/",source_name="Visit Knysna",alt_sources=["https://www.quicket.co.za/events/383515-inspired/"],
    _img="https://www.visitknysna.co.za/wp-content/uploads/2026/10/Inspired-Dance-Show-102026.jpg",
    notes="Contemporary, jazz, hip hop, acro and tap showcase. R120–R150.")
add(title="Ink It Up: fine liner, ink & zine workshop",category="arts",start_date="2026-10-31",time="09:00-12:00",town="Knysna",
    venue="The Deckle Edge",venue_address="19 Queen Street, Knysna",price_from="",ticket_url="",
    source_url="https://www.visitknysna.co.za/whats-on/events/ink-it-up-fine-liner-ink-zine-workshop/",source_name="Visit Knysna",alt_sources=[],
    _img="https://www.visitknysna.co.za/wp-content/uploads/2026/10/Ink-It-Up.jpg",
    notes="Inktober-inspired pen-and-ink workshop making your own zine; materials supplied, 16+, booking essential (Bev, 066 213 2469).")
# Punt in die Wind (iTickets)
add(title="Willem Botha (Punt in die Wind Kunste-Week)",category="concert",start_date="2026-12-23",time="11:00",town="Mossel Bay",venue="Mossel Bay Stadsaal (Town Hall)",venue_address="Mossel Bay Town Hall, Mossel Bay",
    price_from="",ticket_url="https://itickets.co.za/events/486210",source_url="https://itickets.co.za/events/486210",source_name="iTickets",alt_sources=[],notes="Part of Punt in die Wind Kunste-Week.")
for _m in M:
    if _m.get("title")=="George Old Car Show 2027":
        _u="https://itickets.co.za/events/487583"
        if not _m.get("ticket_url"): _m["ticket_url"]=_u
        if _u not in _m.setdefault("alt_sources",[]): _m["alt_sources"].append(_u)
# Visit Mossel Bay – newly published (wp/v2 after 19 Oct)
_S26="Visit Mossel Bay (tourism calendar)"
_GBM=dict(town="Groot Brak",venue="Great Brak River Museum",venue_address="13 Amy Searle Street, Great Brak River")
add(title="ICONIC Walk 2026 (International Day of Persons with Disabilities)",category="funrun",start_date="2026-12-03",time="18:00 (registration 17:00)",town="Mossel Bay",
    venue="Milkwood Primary School sports grounds",venue_address="Mossel Bay",price_from="R50",ticket_url="https://forms.gle/KNzq3DWF5Vc9Yz3U7",
    source_url=MB+"iconic-walk-2026/",source_name=_S26,alt_sources=[],notes="Community awareness walk. R50; register via the online form.")
add(title="Jazz & Ballade in the Summer",category="concert",start_date="2026-12-30",time="18:00-20:30",town="Mossel Bay",
    venue="Mossel Bay Town Hall",venue_address="Wassung Street, Mossel Bay",price_from="",ticket_url="",
    source_url=MB+"jazz-ballade-in-the-summer/",source_name=_S26,alt_sources=[],
    _img="https://visitmosselbay.co.za/wp-content/uploads/2026/10/whatsapp-image-2026-10-20-at-15.27.26.webp",notes="Jazz and ballads evening organised by JC Domingo.")
add(title="National Marine Month talks at the Dias Museum",category="arts",start_date="2026-10-29",time="18:00-19:00",town="Mossel Bay",
    venue="Dias Museum",venue_address="1 Market Street, Mossel Bay",price_from="",ticket_url="",
    source_url=MB+"national-marine-month-at-dias-museum/",source_name=_S26,alt_sources=[],
    _img="https://visitmosselbay.co.za/wp-content/uploads/2026/10/national-marine-month.webp",
    notes="Talks by George Hutton (marine fossils) and William Coetzer (shells). RSVP before 28 Oct.")
add(title="Heritage Walk – Great Brak historical churches & Searle family cemetery",category="nature",start_date="2026-12-17",time="09:30-12:00 (registration 09:45, intro 10:00)",
    source_url=MB+"heritage-walks-great-brak-river-museum/",source_name=_S26,alt_sources=[],price_from="",ticket_url="",
    _img="https://visitmosselbay.co.za/wp-content/uploads/2026/10/groot-brak-museum-events-vir-desember-1.webp",
    notes="About 3 km guided heritage walk hosted by David Franklin, starting at the museum.",**_GBM)
add(title="Hydro Station Walk – Great Brak River Museum",category="nature",start_date="2026-12-30",time="10:00-12:00",
    source_url=MB+"hydro-station-walks-great-brak-river-museum/",source_name=_S26,alt_sources=[],price_from="",ticket_url="",
    _img="https://visitmosselbay.co.za/wp-content/uploads/2026/10/groot-brak-museum-events-vir-desember-3.webp",
    notes="Starts at the museum, then self-drive to Willow Street for the walk.",**_GBM)
add(title="Organ & Piano Recital – Great Brak River Museum",category="concert",start_date="2027-01-06",time="18:00-20:30",
    source_url=MB+"organ-piano-recital/",source_name=_S26,alt_sources=[],price_from="",ticket_url="",
    _img="https://visitmosselbay.co.za/wp-content/uploads/2026/10/groot-brak-museum-events-vir-desember-2.webp",
    notes="Only 35 seats; booking essential.",**_GBM)
# Bitou Birding Festival sessions (On The Route guide, 22 Oct)
OTR22="https://ontheroute.co.za/your-garden-route-event-guide-22-october/"
add(title="Bitou Birding Festival: bird quiz night",category="quiz",start_date="2026-10-28",time="17:30",town="Plettenberg Bay",venue="Down to Earth",venue_address="",price_from="R280",ticket_url="",
    source_url=OTR22,source_name="On The Route (Garden Route event guide)",alt_sources=[],notes="Part of the Bitou Birding Festival.")
add(title="Bitou Birding Festival: A Parliament of Owls",category="nature",start_date="2026-10-30",time="16:30",town="Plettenberg Bay",venue="Raptor Rescue",venue_address="",price_from="R650",ticket_url="",
    source_url=OTR22,source_name="On The Route (Garden Route event guide)",alt_sources=[],notes="Part of the Bitou Birding Festival.")

# ---------------- Venue watchlist check 26 Oct 2026 (Webtickets crawl, iTickets, venue own sites, Visit Mossel Bay) ----------------
_WT="https://www.webtickets.co.za/v2/event.aspx?itemid="
_GAT=dict(venue="The George Arts Theatre",venue_address="The George Arts Theatre, 125 York Street, George Central",lat=-33.956066,lng=22.457985,geo_source="venue (as other George Arts Theatre listings)")
_MCT=dict(venue="Market Community Theatre",venue_address="Market Street, George Central",lat=-33.961403,lng=22.456678,geo_source="venue (as other Market Community Theatre listings)")
add(title="Garden Route Helen O'Grady Drama Academy – Year End Production 2026",category="arts",start_date="2026-11-21",time="From 14:00 (three timeslots, one per class group)",town="George",
    price_from="R80",ticket_url=_WT+"1605648745",source_url=_WT+"1605648745",source_name="Webtickets",alt_sources=[],
    _img="https://content.webtickets.co.za/grhog2026/panel_Webtickets%20image_20261018_170617.png",
    notes="Year-end show by Helen O'Grady drama students from George, Mossel Bay and Oudtshoorn: the primary, youth and adult classes each perform a play prepared during Term 4. Three timeslots, so pick the one for the class you're coming to see. R80-R140.",**_GAT)
add(title="Three in One – Journey to Self (faith drama)",category="arts",start_date="2026-11-13",time="18:30",town="George",
    price_from="R120",ticket_url=_WT+"1605230684",source_url=_WT+"1605230684",source_name="Webtickets",alt_sources=[],
    _img="https://content.webtickets.co.za/calindoprod/panel_Webtickets%20poster_20261011_131733.jpg",
    notes="Third and final part of the 'Journey' stage series: a family torn apart by pride, guilt and broken relationships, with biblical stories brought to life. Adult themes. R120.",**_MCT)
add(title="GROND – Bradwell Dance Collective (contemporary dance)",category="arts",start_date="2026-11-28",time="15:00 and 18:00",town="George",
    price_from="R120",ticket_url=_WT+"1605080971",source_url=_WT+"1605080971",source_name="Webtickets",
    alt_sources=["https://sites.google.com/view/bradwelldancecollective/home"],
    _img="https://content.webtickets.co.za/bradwell/panel_GROND%20POSTER%20web_20261008_222949.jpg",
    notes="New contemporary dance work by George's Bradwell Dance Collective (artistic director Bradley Zeelie) about roots, belonging, memory, loss and the places that shape us: 'the ground remembers'. Two shows, 15:00 and 18:00. R120.",**_MCT)
add(title="Oppi Pot – Johnnie Campher one-man comedy show",category="arts",start_date="2026-12-20",time="18:00",town="Mossel Bay",
    venue="Bravo Lounge, Garden Route Casino",venue_address="1 Pinnacle Point Road, Mossel Bay",price_from="R120",
    ticket_url=_WT+"1606073776",source_url=_WT+"1606073776",source_name="Webtickets",alt_sources=[],
    _img="https://content.webtickets.co.za/johnniecampher/panel_1W_20260124_141735.jpg",
    notes="Veteran comedian Johnnie Campher (KKNK, Woordfees, Grahamstown, Smirnoff comedy festival) plays a range of characters in his one-man show 'Oppi Pot'. R120.")
add(title="Sunday Society – All White Edition",category="concert",start_date="2026-12-06",time="From 12:00",town="Mossel Bay",
    venue="Tau Lifestyle Cafe (TLC)",venue_address="Crotz Road, Asla, Mossel Bay",lat=-34.18126,lng=22.07089,geo_source="Webtickets event page",price_from="R80",
    ticket_url=_WT+"1604476120",source_url=_WT+"1604476120",source_name="Webtickets",alt_sources=[],
    _img="https://content.webtickets.co.za/sundaysociety/panel_sunday_society_1110x740(3)_20261014_091453.jpg",
    notes="Second 'chapter' of the Sunday Society day party: music, good vibes and an all-white dress code. Line-up still to be announced. R80-R100. (Re-added by hand: the Webtickets page no longer carries a Music category, so the automatic harvest dropped it on 26 Oct.)")
# Cape Town & Winelands (music / Christmas / NYE only)
_DT=dict(venue="Dias Tavern",venue_address="Dias Tavern, 11 Imam Haron Rd, Claremont, Cape Town, 7700",lat=-33.983817,lng=18.479692,geo_source="venue (as other Dias Tavern listings)")
add(title="Masterclass 10 @ Dias Tavern – Mark Daniels, Didier Richards & Lesley-Rae Webber",category="concert",start_date="2026-11-08",time="14:00-18:00",town="Cape Town",
    price_from="R200",ticket_url=_WT+"1605742393",source_url=_WT+"1605742393",source_name="Webtickets",alt_sources=[],
    _img="https://content.webtickets.co.za/yonmusicafrica/panel_1000565693_20261020_102846.jpg",
    notes="Sunday afternoon of R&B and jazz with three Cape Town vocalists and the Masterclass Dias Tavern Band (Winston Siljeur, Alan Yon, Greg Higgins, Bjorn Petersen). Dias Tavern is at Villagers RFC, Claremont. R200. Seating reservations: Desiree 073 695 3248.",**_DT)
add(title="Masterclass New Year's Eve 2026 @ Dias Tavern – Leslie Kleinsmith & Ian Smith",category="concert",start_date="2026-12-31",end_date="2027-01-01",time="From 18:00",town="Cape Town",
    price_from="R1,200 pp",ticket_url=_WT+"1597057923",source_url=_WT+"1597057923",source_name="Webtickets",alt_sources=[],
    _img="https://content.webtickets.co.za/yonmusicafrica/panel_1000662129_20260610_035418.jpg",
    notes="NYE dinner-dance with the Masterclass Band, vocalist Leslie Kleinsmith, trumpeter Ian Smith and guests (Keiiy Halford and others). R1,200 per person includes a welcome drink, 3-course meal, a bottle of wine and bubbly at midnight. Table reservations: Desiree 073 695 3248.",**_DT)
add(title="Vusi Nova – Here to Stay National Tour (Cape Town)",category="concert",start_date="2026-11-13",end_date="2026-11-14",time="20:00",town="Cape Town",
    venue="Cape Town City Hall",venue_address="Darling Street, Cape Town City Centre",lat=-33.925199,lng=18.423763,geo_source="venue (as other Cape Town City Hall listings)",price_from="R350",
    ticket_url=_WT+"1600571502",source_url=_WT+"1600571502",source_name="Webtickets",alt_sources=[],
    notes="Vusi Nova celebrates 10 years since 'Naninina' with a concert of his best-loved songs. Two nights, 13 and 14 November. R350-R600.")
add(title="Christmas in the City 2026 – gospel Christmas concert",category="festive",start_date="2026-12-25",time="19:00 (doors 18:00)",town="Cape Town",
    venue="Cape Town City Hall",venue_address="Darling Street, Cape Town City Centre",lat=-33.925199,lng=18.423763,geo_source="venue (as other Cape Town City Hall listings)",price_from="R150",
    ticket_url=_WT+"1605817390",source_url=_WT+"1605817390",source_name="Webtickets",alt_sources=[],
    _img="https://content.webtickets.co.za/conceptsincity/panel_11111111_20261021_140333.jpg",
    notes="Christmas night celebration of gospel music and special performances, presented by Concepts in the City. R150-R180 online, R200 at the door.")
add(title="Lucia in Cape Town 2026 – Swedish Christmas candle procession",category="festive",start_date="2026-12-13",time="15:00 (doors 14:30)",town="Cape Town",
    venue="The Old Biscuit Mill",venue_address="373 Albert Road, Woodstock, Cape Town",lat=-33.927315,lng=18.45745,geo_source="venue (as other Old Biscuit Mill listings)",price_from="R80",
    ticket_url=_WT+"1605054312",source_url=_WT+"1605054312",source_name="Webtickets",alt_sources=[],
    _img="https://content.webtickets.co.za/capetownlucia/panel_Lucia%20in%20Cape%20Town%202026%20copy_20261008_152143.png",
    notes="Sweden's candlelit Lucia procession: singers in white with traditional Lucia songs, plus glögg and festive cheer. Everyone welcome. R80-R150.")
add(title="Slowdown Sundays with Chad Saaiman",category="concert",start_date="2026-11-08",time="14:00",town="Stellenbosch",
    venue="Morgenhof Wine Estate",venue_address="Morgenhof, Stellenbosch",lat=-33.893607,lng=18.86061,geo_source="venue (as other Morgenhof listings)",price_from="R750",
    ticket_url=_WT+"1605208568",source_url=_WT+"1605208568",source_name="Webtickets",alt_sources=[],
    _img="https://content.webtickets.co.za/thehandler711/panel_Chad_Saaiman_Webtickets_1110x740_20261010_233029.png",
    notes="Intimate live R&B/soul afternoon with Chad Saaiman plus an emerging artist, with dining (curated by The Handler Music Man). Seats are limited. R750.")
add(title="An Enchanted Evening with Patrick Dow (with orchestra)",category="concert",start_date="2027-02-18",end_date="2027-02-20",time="19:30",town="Cape Town",
    venue="Baxter Theatre Centre",venue_address="Baxter Theatre Centre, Main Rd, Rondebosch",lat=-33.956847,lng=18.470494,geo_source="venue (as other Baxter listings)",price_from="R220",
    ticket_url=_WT+"1604140215",source_url="https://baxter.uct.ac.za/events/enchanted-evening-patrick-dow",source_name="Baxter Theatre Centre",alt_sources=[_WT+"1604140215"],
    _img="https://content.webtickets.co.za/baxtertheatre/panel_An%20Enchanted%20Evening%20with%20Patrick%20Dow_20261006_173409.png",
    notes="British baritone Patrick Dow's South African debut in the Baxter Concert Hall: opera to musicals with a live orchestra (conductor Brandon Phillips), soprano Lynelle Kenned and the South African Youth Choir. Three nights, 18-20 Feb. 90-120 min with interval. R220-R440.")
_QO=dict(town="Cape Town",venue="Quentin at Oakhurst",venue_address="Oakhurst Farm, Main Road, Hout Bay",lat=-34.0205556,lng=18.3747623,geo_source="nominatim (suburb)")
add(title="Christmas Eve Dinner at Quentin at Oakhurst, Hout Bay",category="festive",start_date="2026-12-24",time="19:00",price_from="R1,850 pp",
    ticket_url="https://oakhurstbarn.com/menu/christmas-eve-dinner/",source_url="https://oakhurstbarn.com/menu/christmas-eve-dinner/",source_name="Quentin at Oakhurst (official site)",alt_sources=[],
    notes="Christmas Menu 2026: Brut with gravadlax blinis, vichyssoise with Kalahari truffle, Cape seafood salad, goose liver terrine, buchu sorbet, roast duck with apricot and pecan stuffing, Christmas pudding and mince pies. R1,850 per person, under-12s R395. Bookings: 021 790 4888, bookings@oakhurstbarn.com.",**_QO)
add(title="New Year's Eve Dinner at Quentin at Oakhurst, Hout Bay",category="festive",start_date="2026-12-31",time="20:00",price_from="R2,950 pp",
    ticket_url="https://oakhurstbarn.com/menu/new-years-eve-dinner/",source_url="https://oakhurstbarn.com/menu/new-years-eve-dinner/",source_name="Quentin at Oakhurst (official site)",alt_sources=[],
    notes="NYE Menu 2026 with free-flowing Champagne: MCC and gravadlax amuse-bouche, starters, then whisky-butter flamed lobster tails or smoked ostrich, Calvinia lamb loin or kingklip with seared scallops, and a dark chocolate ganache cake. Vegan menu available. R2,950 per person. Bookings: 021 790 4888, bookings@oakhurstbarn.com.",**_QO)

# ---------------- Weekly refresh 2 Nov 2026 ----------------
_QP="/events/"
_q19("405544",_QP+"405544-sedgefield-sunset-family-festive-fun/","1012052_0.jpeg",-34.0334435,22.8020763,
    title="Secret Sunset – Sedgefield Family Festive Fun (Secret Sunrise Garden Route)",category="community",start_date="2026-11-14",time="18:15-19:15",town="Sedgefield",
    venue="PiliPili Beach Restaurant",venue_address="2 Claude Urban Dr, Myoli Beach, Sedgefield",price_from="R80",
    notes="Secret Sunrise Garden Route's family sunset session on Myoli Beach: an hour of headphone dancing and festive fun for the whole family. Tickets R80-R180 on Quicket.")
_q19("405979",_QP+"405979-clarinet-danre-strydom-and-piano-catherine-foxcroft-duo-recital/","1013241_0.jpeg",-34.0340843,23.0479469,
    title="Knysna Music Society: Danré Strydom (clarinet) & Catherine Foxcroft (piano) duo recital",category="concert",start_date="2026-11-16",time="18:30-21:00",town="Knysna",
    venue="Knysna NG Kerk",venue_address="30 Fitchat St, Knysna",price_from="R50",
    notes="Knysna Music Society classical recital: clarinet and piano duo. Adults R200, reduced prices from R50 on Quicket.")
_q19("405550",_QP+"405550-tuiniqua-kersfees-ete/","1012136_0.jpeg",-33.95549,22.4641914,
    title="Tuiniqua Kersete with Michael Lindt (Christmas dinner)",category="festive",start_date="2026-11-26",time="18:00-23:00",town="George",
    venue="Tuiniqua Care Centre",venue_address="13 Kerk St, Bodorp, George",price_from="R200",
    notes="Christmas dinner fundraiser for the Tuiniqua Care Centre with entertainment by singer Michael Lindt. R200 per person on Quicket.")
_q19("405137",_QP+"405137-ontdek-god-in-jou-boksie/","1010875_0.jpeg",-34.0769119,22.0505,
    title="Ontdek God in jou Boksie – one-day faith conference (Partner with Jesus)",category="community",start_date="2026-11-28",time="07:00-17:30",town="Mossel Bay",
    venue="Misty Valley Farm",venue_address="Misty Valley Farm, R328, Brandwacht, Mossel Bay",price_from="R200",
    notes="Afrikaans one-day Christian conference on a farm outside Mossel Bay, presented by Partner with Jesus. R200 on Quicket.")
_q19("402607",_QP+"402607-jeremy-loops-live-in-knysna/","1011515_0.jpeg",-34.0629959,23.0711117,
    title="Jeremy Loops live in Knysna (Better Live)",category="concert",start_date="2026-12-17",time="19:30 (gates 17:30)",town="Knysna",
    venue="Blend Country Restaurant & Pub",venue_address="George Rex Dr, Knysna",price_from="R350",
    notes="Jeremy Loops summer show at Blend, Knysna. Phase 1 R350 (until 23 Nov), then R395, R420 at the gate; kids R250.")
_q19("402669",_QP+"402669-dinkz-christian-rap-concert/","1007644_0.png",-34.0628929,23.3660183,
    title="Dinkz Christian rap concert",category="concert",start_date="2026-12-18",end_date="2026-12-19",time="18:00",town="Plettenberg Bay",
    venue="Piesang Valley Community Hall",venue_address="7 Green Point Ave, Plettenberg Bay",price_from="R60",
    notes="Christian hip-hop concert by Dinkz. Tickets R60-R140 on Quicket.")
_q19("404720",_QP+"404720-wet-n-wild-the-bassline-society/","1011302_0.jpeg",-34.02977,22.93848,
    title="Wet n Wild – The Bassline Society (day-to-night party)",category="festival",start_date="2026-12-19",end_date="2026-12-20",time="10:00-02:00",town="Knysna",
    venue="Blackwaters River Lodge & Mashie Golf Course",venue_address="N2, Goukamma, Knysna",price_from="R250",
    notes="Summer day-to-night electronic music party by The Bassline Society at Blackwaters on the Goukamma River. From R250 on Quicket.")
_q19("406081",_QP+"406081-keanan-eksteen-ft-battersby-live-in-knysna/","1013523_0.jpeg",-34.0629959,23.0711117,
    title="Keanan Eksteen ft Battersby live in Knysna",category="concert",start_date="2026-12-19",time="19:00 (gates 17:00)",town="Knysna",
    venue="Blend Country Restaurant & Pub",venue_address="George Rex Dr, Knysna",price_from="R200",
    notes="Keanan Eksteen with Battersby at Blend, Knysna. Phase 1 R200 (until 30 Nov), then R220, R240 at the gate; kids R140.")
_q19("403802",_QP+"403802-all-night-long-tribute-lionel-richie/","1014245_0.jpeg",-34.1959,22.0907,
    title="All Night Long – Lionel Richie tribute (Gift Gwe + live band)",category="concert",start_date="2026-12-19",time="20:00-22:00 (doors 19:00)",town="Mossel Bay",
    venue="Bravo Lounge, Garden Route Casino",venue_address="Garden Route Casino, Pinnacle Point, Mossel Bay",price_from="R150",
    notes="Lionel Richie tribute show by Gift Gwe and a live band. R150 on Quicket.")
_q19("405105",_QP+"405105-lgbt-social-networking-georgegarden-route-thursday-19-november-530-pm-tigers-mi/","1012790_0.jpeg",-33.9596176,22.4667912,
    title="Village Drinks – LGBT social networking evening (George/Garden Route)",category="community",start_date="2026-11-19",time="17:30-20:30",town="George",
    venue="Tiger's Milk George",venue_address="23 Courtenay St, George",price_from="R75",
    notes="Relaxed LGBT+ social networking drinks for the Garden Route. R75 online, R90 at the door.")
# Carpe Musicam 2026 festive concerts (dates/times/venues from carpemusicam.co.za and George Herald 28 Oct 2026)
_CM="https://www.carpemusicam.co.za/"; _GH="https://www.georgeherald.com/Entertainment/Article/eyes-on-arts-upcoming-entertainment-highlights-in-george-and-surrounds-202610280211"
_CMI="https://carpemusicam.co.za/wp-content/uploads/2021/03/Carpe-Musicam-Town-Hall-©Keran-Elah-2-400x516.jpg"
add(title="Carpe Musicam: Sounds of the Season (Dias Museum)",category="concert",start_date="2026-11-29",time="15:30",town="Mossel Bay",
    venue="Dias Maritime Museum",venue_address="1 Market Street, Mossel Bay",ticket_url=_CM,source_url=_CM,source_name="Carpe Musicam (official site)",alt_sources=[_GH],_img=_CMI,
    notes="Carpe Musicam orchestra and choir festive concert 'Sounds of the Season'. Tickets via carpemusicam.co.za.")
add(title="Carpe Musicam: O Holy Night (Sedgefield)",category="concert",start_date="2026-12-06",time="15:30",town="Sedgefield",
    venue="NG Kerk / DRC Sedgefield",venue_address="Cnr Hoopoe & Swallow Streets, Sedgefield",ticket_url=_CM,source_url=_CM,source_name="Carpe Musicam (official site)",alt_sources=[_GH],_img=_CMI,
    notes="Carpe Musicam Christmas concert 'O Holy Night'. Tickets via carpemusicam.co.za.")
add(title="Carpe Musicam: O Holy Night (George)",category="concert",start_date="2026-12-11",time="19:00",town="George",
    venue="Hoërskool Outeniqua (Outeniqua High School)",venue_address="Hoërskool Outeniqua, York Street, George",ticket_url=_CM,source_url=_CM,source_name="Carpe Musicam (official site)",alt_sources=[_GH],_img=_CMI,
    notes="Carpe Musicam Christmas concert 'O Holy Night'. Tickets via carpemusicam.co.za.")
add(title="Carpe Musicam: O Holy Night (Mossel Bay Town Hall)",category="concert",start_date="2026-12-13",time="18:00",town="Mossel Bay",
    venue="Mossel Bay Town Hall",venue_address="101 Marsh Street, Mossel Bay",ticket_url=_CM,source_url=_CM,source_name="Carpe Musicam (official site)",alt_sources=[_GH],_img=_CMI,
    notes="Carpe Musicam Christmas concert 'O Holy Night'. Tickets via carpemusicam.co.za.")
# Knysna Diary (knysna.n2rs.com) new 2026/27 listings
_KD="https://www.knysna.n2rs.com/knysna-diary.html"
add(title="Tower2Sea Trail Run (Buffelsnek Fire Tower to Thesen Island)",category="funrun",start_date="2026-12-20",time="Sunrise start",town="Knysna",
    venue="Buffelsnek Fire Tower to Thesen Harbour Town",venue_address="Thesen Harbour Town, Knysna",source_url=_KD,source_name="Knysna Diary",
    notes="3rd edition. Downhill trail run from the Buffelsnek Fire Tower above the Knysna forest, on gravel roads, forest singletrack, elephant trails and parts of the Outeniqua Hiking Trail, finishing on Thesen Island.")
add(title="Toy Run George 2026 (charity motorcycle ride)",category="community",start_date="2026-11-29",time="",town="George",
    venue="Boulevard Shopping Centre to Moth Hall, Loerie Park",venue_address="Moth Hall, Loerie Park, George",source_url=_KD,source_name="Knysna Diary",
    notes="45th Toy Run: charity motorcycle ride carrying toys for needy children, from the Boulevard Shopping Centre to the Moth Hall. Everyone welcome on foot, bicycle, motorcycle or car.")
add(title="Golden Retriever Gathering (Plett)",category="community",start_date="2027-01-03",time="",town="Plettenberg Bay",
    venue="Piesang Valley Sportsfield",venue_address="Piesang Valley Sportsfield, Plettenberg Bay",source_url=_KD,source_name="Knysna Diary",
    notes="Golden Retriever get-together with swimming, games, agility, field work, showing and shopping.")
add(title="Plettenberg Bay Grand Prix (showjumping)",category="sport",start_date="2026-11-04",end_date="2026-11-08",time="",town="Plettenberg Bay",
    venue="Robberg Equestrian Park",venue_address="Robberg Equestrian Park, Plettenberg Bay",source_url=_KD,source_name="Knysna Diary",
    notes="Five days of showjumping plus a shopping village of equestrian and lifestyle brands.")
add(title="Plett Open Gardens 2026",category="nature",start_date="2026-11-14",time="",town="Plettenberg Bay",
    venue="Private gardens, Plettenberg Bay",venue_address="Plettenberg Bay",source_url=_KD,source_name="Knysna Diary",
    notes="13th edition: five private gardens with spectacular views, a mix of indigenous and exotic gardens.")
add(title="Mahjong Charity Tournament (Knysna)",category="community",start_date="2026-11-12",time="",town="Knysna",
    venue="Knysna Golf Club",venue_address="Knysna Golf Club, Knysna",source_url=_KD,source_name="Knysna Diary",
    notes="A day of mahjong, friendship and giving for charity.")
add(title="Rock and Surf Super Pro League – Grootbrak (catch-and-release angling)",category="sport",start_date="2027-01-16",time="",town="Groot Brak",
    venue="Grootbrak",venue_address="Groot Brakrivier",source_url=_KD,source_name="Knysna Diary",
    notes="Catch-and-release shore angling league round; anglers can join on the day.")
add(title="Rock and Surf Super Pro League – Groenvlei (catch-and-release angling)",category="sport",start_date="2027-01-30",time="",town="Sedgefield",
    venue="Groenvlei",venue_address="Groenvlei, Sedgefield",source_url=_KD,source_name="Knysna Diary",
    notes="Catch-and-release shore angling league round; anglers can join on the day.")
# Visit Mossel Bay calendar (seen via the site's event list, 2 Nov 2026)
add(title="Christmas Wreath Workshop (clay) at Umhlaba Pottery",category="arts",start_date="2026-11-07",time="10:00-13:00",town="Mossel Bay",
    venue="Umhlaba Pottery",venue_address="11 Kloof Street, Mossel Bay",price_from="R475",
    ticket_url="https://visitmosselbay.co.za/event/christmas-wreath-workshop/",source_url="https://visitmosselbay.co.za/event/christmas-wreath-workshop/",source_name="Visit Mossel Bay (tourism calendar)",
    _img="https://visitmosselbay.co.za/wp-content/uploads/2026/10/861996277_1582925323875169_875680136242954295_n.webp",
    notes="Festive morning making a clay Christmas wreath, with a mimosa or two. From R475. Bookings: studio@umhlabapottery.co.za, 084 868 2114.")
add(title="FLOURISH – an inspiring event for women",category="community",start_date="2026-11-07",time="08:30-13:00",town="Mossel Bay",
    venue="Old Mutual, 5th Floor, Plaza Aquada",venue_address="55 Marsh Street, Mossel Bay",price_from="R350",
    ticket_url="https://visitmosselbay.co.za/event/flourish-an-inspiring-event-for-women/",source_url="https://visitmosselbay.co.za/event/flourish-an-inspiring-event-for-women/",source_name="Visit Mossel Bay (tourism calendar)",
    _img="https://visitmosselbay.co.za/wp-content/uploads/2026/10/img_7597.webp",
    notes="Morning of talks and connection for women (Connect, Learn, Grow, Thrive) with Coach Isabella. From R350. Info: 060 147 5994.")
# Howler / Webtickets new listings
add(title="Goldfish – Stanley Island, Plett (Corona Sunsets Summer Tour)",category="concert",start_date="2026-12-30",time="12:00-21:00",town="Plettenberg Bay",
    venue="Island Beach Bar, Stanley Island",venue_address="Stanley Island, Plettenberg Bay",price_from="R1,000",
    ticket_url="https://ag.howler.co.za/gf30dec26",source_url="https://ag.howler.co.za/gf30dec26",source_name="Howler",alt_sources=["https://ag.howler.co.za/events/goldfish-stanley-island-30-december-2026-4882"],
    _img="https://d1as2iufift1z3.cloudfront.net/rails/active_storage/blobs/proxy/eyJfcmFpbHMiOnsibWVzc2FnZSI6IkJBaHBBMG1qQXc9PSIsImV4cCI6bnVsbCwicHVyIjoiYmxvYl9pZCJ9fQ==--4cef5e1021b6d5330b6cb864ed2100741027a1fa/30Dec_EventArtwork_1920x1080%20(2).png",
    notes="Goldfish live on Stanley Island in the Keurbooms lagoon. From R1,000 on Howler. (The event blurb mentions 27 December, but the listing date and title say 30 December.)")
add(title="DREAMING OUT LOUD FESTIVAL 2026 ft Neon Dreams & Byrne – Plettenberg Bay",category="concert",start_date="2026-12-28",time="18:00",town="Plettenberg Bay",
    venue="Plettenberg Bay (venue not stated on listing)",venue_address="Plettenberg Bay",price_from="R190",
    ticket_url="https://www.webtickets.co.za/v2/event.aspx?itemid=1606372346",source_url="https://www.webtickets.co.za/v2/event.aspx?itemid=1606372346",source_name="Webtickets",
    _img="https://content.webtickets.co.za/cr8ifsweatshop/panel_WEBTICKET 1_20261009_083630.jpg",
    notes="Canadian band Neon Dreams with SA singer-songwriter Byrne, Plett leg of the Dreaming Out Loud tour. All ages, under-10s free. R190 to R6,500 (VIP stage pod for 6).")
add(title="New Year's Day Tripping ft Ben Böhmer",category="concert",start_date="2027-01-01",end_date="2027-01-02",time="15:00-02:00",town="Cape Town",
    venue="Cabo Beach",venue_address="12 S Arm Rd, V&A Waterfront, Cape Town",price_from="R550",
    ticket_url="https://musicpeople.howler.co.za/mp1jan27",source_url="https://musicpeople.howler.co.za/mp1jan27",source_name="Howler",
    _img="https://d1as2iufift1z3.cloudfront.net/rails/active_storage/blobs/proxy/eyJfcmFpbHMiOnsibWVzc2FnZSI6IkJBaHBBL2FrQXc9PSIsImV4cCI6bnVsbCwicHVyIjoiYmxvYl9pZCJ9fQ==--131de31ae6bea919515aa5b0e92e4f0e752ad9ee/DTF27-launch-cover.png",
    notes="Music People's New Year's Day party with German producer Ben Böhmer at Cabo Beach. From R550 on Howler.")

# ---------------- Venue watchlist check 2 Nov 2026 (Hennie's November posters, iTickets search, Quicket, Bandsintown, venue sites) ----------------
_HN="https://www.therealhennies.co.za/img/posters/whatson-nov-2026/%s.jpg"
_HG=dict(town="George",venue="Hennie's George",venue_address="42 York Street, George",lat=-33.9658718,lng=22.4512367,geo_source="nominatim")
_hq2=_weekly({1},start="2026-11-03")
add(title="Quiz Night at Hennie's George (Tuesdays)",category="quiz",start_date=_hq2[0],end_date=_hq2[-1],occurrences=_hq2,
    recurrence="Every Tuesday, 19:00",time="19:00",price_from="Free",ticket_url="",
    source_url=_HN%"george",source_name="Hennie's George (November 2026 What's On poster)",alt_sources=["https://www.therealhennies.co.za/branches/hennies-george"],_img=_HN%"george",
    notes="Pub quiz night, moved from Thursdays to Tuesdays from November 2026 (the poster lists both Noot vir Noot and Quiz Night as 'Every Tuesday 19:00'). Free entry, first come, first served. Dates after November follow the weekly pattern and are not yet confirmed. Enquiries: 062 579 8350.",**_HG)
add(title="Jovan live at Hennie's George",category="concert",start_date="2026-11-28",time="18:00",price_from="Free",ticket_url="",
    source_url=_HN%"george",source_name="Hennie's George (November 2026 What's On poster)",alt_sources=["https://www.therealhennies.co.za/branches/hennies-george"],_img=_HN%"george",
    notes="Live music at Hennie's George. Free entry, first come, first served (per the branch's November 2026 What's On poster).",**_HG)
_HM=dict(town="Mossel Bay",venue="Hennie's Mosselbaai",venue_address="Shop 20, Bay View Shopping Centre, Da Gama Street, Da Nova, Mossel Bay",
         lat=-34.180495494410756,lng=22.132665027924084,geo_source="official branch page")
for _t,_wd,_wdn,_cat,_desc in [("Musical Bingo at Hennie's Mosselbaai (Tuesdays)",1,"Tuesday","community","Music bingo night"),
                               ("Musical Quiz at Hennie's Mosselbaai (Thursdays)",3,"Thursday","quiz","Music quiz night")]:
    _d=_weekly({_wd},start="2026-11-02")
    add(title=_t,category=_cat,start_date=_d[0],end_date=_d[-1],occurrences=_d,recurrence="Every %s, 18:00"%_wdn,time="18:00",price_from="Free",ticket_url="",
        source_url=_HN%"mosselbaai",source_name="Hennie's Mosselbaai (November 2026 What's On poster)",alt_sources=["https://www.therealhennies.co.za/branches/hennies-mosselbaai"],_img=_HN%"mosselbaai",
        notes="%s at the new Hennie's branch in Bay View Shopping Centre, Da Nova. Free entry, first come, first served. The November 2026 What's On poster says 'Every %s 18:00'; dates after November follow that weekly pattern and are not yet confirmed. Enquiries: 084 632 0405, mosselbaaigm@therealhennies.co.za."%(_desc,_wdn),**_HM)
_HD=dict(town="Cape Town",venue="Hennie's Durbanville",venue_address="7B Pampoenkraal Lane, Durbanville, Cape Town",lat=-33.8327892,lng=18.6479816,geo_source="nominatim (street)")
_HBr=dict(town="Cape Town",venue="Hennie's Brackenfell",venue_address="Shop 57, Brackenfell Shopping Centre, Old Paarl Road, Brackenfell, Cape Town",lat=-33.8674704,lng=18.7062255,geo_source="nominatim (street, approximate)")
for _a,_d,_tm,_slug,_V in [("Brandon Miles","2026-11-04","20:30","durbanville",_HD),("Albert Smith","2026-11-07","20:30","durbanville",_HD),
                           ("Kruger & Tutu","2026-11-13","20:30","durbanville",_HD),("Karel Bester","2026-11-21","20:30","durbanville",_HD),
                           ("Skye","2026-11-27","20:30","durbanville",_HD),("Danielle","2026-11-28","20:30","durbanville",_HD),
                           ("AJ van der Mescht","2026-11-07","16:00","brackenfell",_HBr),("Brandon Miles","2026-11-21","20:00","brackenfell",_HBr)]:
    add(title="%s live at %s"%(_a,_V["venue"]),category="concert",start_date=_d,time=_tm,price_from="Free",ticket_url="",
        source_url=_HN%_slug,source_name="%s (November 2026 What's On poster)"%_V["venue"],alt_sources=["https://www.therealhennies.co.za/branches/hennies-"+_slug],_img=_HN%_slug,
        notes="Live music at %s. Free entry, first come, first served (per the branch's November 2026 What's On poster)."%_V["venue"],**_V)
_q19(405342,"/events/405342-booshle-g-love-is-free-tour-ft-jake-isaac-uk/","1012468_0.jpeg",-34.0629959,23.0711117,
    title="Booshle G – Love is Free Tour ft. Jake Isaac (UK)",category="concert",start_date="2027-04-11",time="Doors 17:00, show 18:15",price_from="R250",
    notes="Knysna leg of Booshle G's 2027 international Love is Free tour, with UK singer-songwriter Jake Isaac opening (18:15-18:45) and Booshle G 19:00-20:30. General R250, Priority R350, VIP R550. Presented by Better Live.",**BLEND)
add(title="Spoegwolf en Deon Meiring live in Stilbaai",category="concert",start_date="2026-12-17",end_date="2026-12-18",occurrences=["2026-12-17","2026-12-18"],
    time="Doors 14:00",town="Still Bay",venue="The Stables Eatery & Bar",venue_address="220 Main Road, Still Bay East",price_from="R350",
    ticket_url="https://itickets.co.za/events/487717",source_url="https://itickets.co.za/events/487717",source_name="iTickets",_img="https://itickets.co.za/parts/eimages/487717.jpg",
    notes="Spoegwolf and Deon Meiring at The Stables (Feesterrein festival grounds) on two days, Thursday 17 and Friday 18 December, doors 14:00. General admission R350 per day on iTickets.",
    lat=-34.3514366,lng=21.415163,geo_source="event page")
add(title="Ryno Velvet live at Die Bush Lapa",category="concert",start_date="2026-12-17",time="19:30",town="George",
    venue="Die Bush Lapa (Herold's Bay Eco Resort)",venue_address="Herold's Bay Eco Resort, Oubaai Road, Herold's Bay, George",price_from="",ticket_url="",
    source_url="https://www.bandsintown.com/e/108797844-ryno-velvet-at-die-bush-lapa",source_name="Bandsintown",alt_sources=["https://www.bandsintown.com/a/717734-ryno-velvet"],
    notes="Ryno Velvet live at Die Bush Lapa, Herold's Bay, listed on the artist's Bandsintown tour dates. Tickets not yet on sale (the venue usually sells through Webtickets); check Die Bush Lapa (044 851 0113) for details.")
_TP="https://www.theplettenberghotel.com/whats-on/"
_TPV=dict(town="Plettenberg Bay",venue="The Plettenberg",venue_address="40 Church Street, Plettenberg Bay",ticket_url=_TP,source_url=_TP,source_name="The Plettenberg (official What's On page)")
for _t,_d,_pr,_pdf,_n in [("Christmas Eve Dinner at The Plettenberg","2026-12-24","R1,685 pp","TP-Christmas-EVE","Christmas Eve set dinner: glass of sparkling wine, amuse-bouche, then starters such as smoked duck terrine with Parma ham."),
                          ("Christmas Lunch at The Plettenberg","2026-12-25","R1,685 pp","TP-Christmas-Lunch","Christmas Day set lunch: glass of sparkling wine, amuse-bouche, then starters such as smoked duck terrine with Parma ham."),
                          ("New Year's Eve Dinner at The Plettenberg","2026-12-31","R2,125 pp","TP-NYE","New Year's Eve set dinner: glass of sparkling wine and canapés (prawn cocktail, onion tartlet, beef wonton), then starters such as cured springbok carpaccio.")]:
    _m="https://www.theplettenberghotel.com/wp-content/uploads/2026/10/%s.pdf"%_pdf
    add(title=_t,category="festive",start_date=_d,time="",price_from=_pr,alt_sources=[_m,_m.replace(".pdf","-V.pdf")],
        notes=_n+" %s per person (vegetarian menu available). Menu: %s. Bookings: reservations@collectionmcgrath.com, 044 533 2030."%(_pr.replace(" pp",""),_m),**_TPV)

# ---------------- Weekly refresh 9 Nov 2026: Quicket (Algolia search, new since 2 Nov) ----------------
_q19('182046','/events/182046-garden-route-reggae-day/','1016539_0.jpeg',-34.01311,23.3725681,title='Garden Route Reggae Day',category='festival',start_date='2026-11-28',time='09:00-21:00',town='Plettenberg Bay',venue='The CannaClub',venue_address='Rietvlei Road, Rietvlei, Plettenberg Bay',price_from='R100',notes="Full-day reggae event in Bitou ('positive vibrations, incredible energy and top-tier reggae'). R100 on Quicket.")
_q19('405176','/events/405176-kurland-trail-run/','1017814_0.jpeg',-33.94247,23.49136,title='Kurland Trail Run (Kurland Athletics)',category='funrun',start_date='2026-12-05',time='07:00-12:00',town="Plettenberg Bay",venue='Kurland Rugby Fields',venue_address='Kurland, near Plettenberg Bay',price_from='R160',notes="Kurland Athletics trail run, 'to keep our kids running'. Two entry prices (R160 / R210) on Quicket.")
_q19('405130','/events/405130-george-padel-festival/','1019006_0.jpeg',-33.9677,22.44818,title='George Padel Festival (George Art, Culture and Sport Festival)',category='sport',start_date='2026-12-12',time='08:00-16:00',town='George',venue='Virgin Active Padel Club, George',venue_address='27 York Street, Dormehls Drift, George',price_from='R350',notes='Day of padel action and competition at Virgin Active Padel Club, part of the George Art, Culture and Sport Festival. From R350 on Quicket.')
_q19('406571','/events/406571-lest-we-forget-a-choral-celebration/','1017012_0.jpeg',-34.0543556,23.3747044,title='Lest We Forget – A Choral Celebration (Seaside Choristers)',category='concert',start_date='2026-12-12',time='18:30-19:30',town='Plettenberg Bay',venue="St Peter's Anglican Church Hall",venue_address='24 Church Street, Plettenberg Bay',price_from='R150',notes='Seaside Choristers and Musicians in a choral celebration over two evenings (12 and 13 Dec). Quicket lists R150 and a free ticket type.',end_date='2026-12-13')
_q19('405872','/events/405872-country-roads-ft-the-morning-after-band-st-francis-brewery/','1013567_0.jpeg',-34.1653175,24.8276653,title='Country Roads ft. The Morning After Band @ St Francis Brewery',category='concert',start_date='2026-12-13',time='19:30-21:30',town='St Francis Bay',venue='St Francis Brewing Company',venue_address='171 Saint Francis Drive, St Francis Bay',price_from='R150',notes='Live country music at St Francis Brewery. Booking instructions and table areas on the Quicket page; from R150.')
_q19('405900','/events/405900-leisure-loops-for-good-lungs/','1016946_0.png',-34.06745,23.0616722,title='Leisure Loops for Good Lungs (4 mornings, Leisure Isle)',category='funrun',start_date='2026-12-15',time='07:15-08:30',town='Knysna',venue='The Park opposite Coffee Craft, Leisure Isle',venue_address='18 Kings Way, Leisure Isle, Knysna',price_from='R265',notes='Four mornings (15-18 Dec) of running and walking on Leisure Isle in support of a bigger purpose (Good Lungs). R265 on Quicket.',end_date='2026-12-18')
_q19('405868','/events/405868-jeremy-loops-st-francis-brewery/','1017932_0.jpeg',-34.1653175,24.8276653,title='Jeremy Loops @ St Francis Brewery',category='concert',start_date='2026-12-15',time='19:30-21:30',town='St Francis Bay',venue='St Francis Brewing Company',venue_address='171 Saint Francis Drive, St Francis Bay',price_from='R265',notes='Jeremy Loops live at St Francis Brewery. From R265 on Quicket.')
_q19('407057','/events/407057-jan-blohm-in-wilderness/','1018618_0.jpeg',-33.9930534,22.5771751,title='Jan Blohm in Wilderness (16 Dec)',category='concert',start_date='2026-12-16',time='20:00-21:00',town='Wilderness',venue='The Anew Hotel Wilderness',venue_address='6 George Road, Wilderness',price_from='R200',notes="Jan Blohm's theatre-style show of music, poetry and stories (Afrikaans). R200-R290 on Quicket.")
_q19('407104','/events/407104-jan-blohm-in-wilderness/','1018805_0.jpeg',-33.9930534,22.5771751,title='Jan Blohm Akoesties in Wilderness (17 Dec)',category='concert',start_date='2026-12-17',time='20:00-21:00',town='Wilderness',venue='The Anew Hotel Wilderness',venue_address='6 George Road, Wilderness',price_from='R200',notes="Jan Blohm's acoustic theatre-style show of music, poetry and stories (Afrikaans). R200-R290 on Quicket.")
_q19('406655','/events/406655-jan-blohm-in-knysna/','1017016_0.jpeg',-34.00522,23.03852,title='Jan Blohm Akoesties in Knysna (Simola)',category='concert',start_date='2026-12-18',time='20:00-21:20',town='Knysna',venue='Simola Hotel, Country Club & Spa',venue_address='1 Old Cape Road, Knysna',price_from='R200',notes="Jan Blohm's acoustic theatre-style show of music, poetry and stories (Afrikaans). R200-R290 on Quicket.")
_q19('406852','/events/406852-louise-carver-presents-a-coastal-christmas-plett/','1017706_0.jpeg',-33.95576,23.47656,title='Louise Carver presents: A Coastal Christmas (Bramon Wine Estate)',category='festive',start_date='2026-12-18',time='17:00-19:00',town='Plettenberg Bay',venue='Bramon Wine Estate',venue_address='Plot 9 of Farm 302, The Crags, Plettenberg Bay',price_from='R390',notes="'A Christmas Exhale' at Bramon Wine Estate, 17:00-19:00. R390-R490 on Quicket.")
_q19('406159','/events/406159-grapes-and-gatherings/','1019009_0.jpeg',-34.05067,24.9101543,title='Grapes & Gatherings – wine festival & Christmas market (The Rose Barn)',category='festival',start_date='2026-12-19',time='11:00-20:00',town='Jeffreys Bay',venue='The Rose Barn',venue_address='Die Erfie Farm, Jeffreys Bay',price_from='R300',notes='Wine festival and Christmas market at The Rose Barn. R300 and R1,200 ticket types on Quicket.')
_q19('405882','/events/405882-matthew-mole-st-francis-brewery/','1013541_0.jpeg',-34.1653175,24.8276653,title='Matthew Mole @ St Francis Brewery',category='concert',start_date='2026-12-21',time='19:30-21:30',town='St Francis Bay',venue='St Francis Brewing Company',venue_address='171 Saint Francis Drive, St Francis Bay',price_from='R200',notes='Matthew Mole live at St Francis Brewery. From R200 on Quicket.')
_q19('405885','/events/405885-watershed-st-francis-brewery/','1019796_0.jpeg',-34.1653175,24.8276653,title='Watershed @ St Francis Brewery',category='concert',start_date='2026-12-28',time='19:30-21:30',town='St Francis Bay',venue='St Francis Brewing Company',venue_address='171 Saint Francis Drive, St Francis Bay',price_from='R150',notes='Watershed live at St Francis Brewery. From R150 on Quicket.')
_q19('405875','/events/405875-will-linley-st-francis-brewery/','1018765_0.jpeg',-34.1653175,24.8276653,title='Will Linley @ St Francis Brewery',category='concert',start_date='2026-12-18',time='13:00-15:00',town='St Francis Bay',venue='St Francis Brewing Company',venue_address='171 Saint Francis Drive, St Francis Bay',price_from='R150',notes='Will Linley live at St Francis Brewery. From R150 on Quicket.')
_q19('404836','/events/404836-jesse-clegg-st-francis-brewery/','1013192_0.jpeg',-34.1653175,24.8276653,title='Jesse Clegg @ St Francis Brewery',category='concert',start_date='2027-01-04',time='19:30-21:00',town='St Francis Bay',venue='St Francis Brewing Company',venue_address='171 Saint Francis Drive, St Francis Bay',price_from='R150',notes='Jesse Clegg live at St Francis Brewery. From R150 on Quicket.')
_q19('406462','/events/406462-juan-boucher/','1016476_0.jpeg',-34.05312,24.9232521,title='Juan Boucher – Nuwe Musiek in my Kombuis (Jeffreys Bay)',category='concert',start_date='2026-12-16',time='20:30-21:30',town='Jeffreys Bay',venue='30 Diaz Road, Jeffreys Bay',venue_address='30 Diaz Road, Jeffreys Bay',price_from='R280',notes="Juan Boucher live, 'Nuwe Musiek in my Kombuis'. R280 on Quicket.")
_q19('406138','/events/406138-sunset-sweatshop-live-in-knysna/','1017911_0.jpeg',-34.0629959,23.0711117,title='Sunset Sweatshop live in Knysna (Better Live)',category='concert',start_date='2026-12-23',time='19:30-21:00',town='Knysna',venue='Blend Country Restaurant & Pub',venue_address='George Rex Drive, Knysna',price_from='R160',notes='Sunset Sweatshop at Blend, Knysna. R160-R250 on Quicket.')
_q19('406762','/events/406762-black-cat-bones-and-bam-bam-brown-live-in-knysna/','1017326_0.jpeg',-34.0629959,23.0711117,title='Black Cat Bones & Bam Bam Brown live in Knysna (Better Live)',category='concert',start_date='2026-12-29',time='15:00-18:00',town='Knysna',venue='Blend Country Restaurant & Pub',venue_address='George Rex Drive, Knysna',price_from='R140',notes='Black Cat Bones (20th year) with Bam Bam Brown at Blend, Knysna, afternoon show. R140-R240 on Quicket.')
_q19('406448','/events/406448-watershed-live-at-bramon-plettenberg-bay/','1016433_0.png',-33.95576,23.47656,title='Watershed LIVE at Bramon Wine Estate, Plettenberg Bay',category='concert',start_date='2026-12-29',time='15:00-20:00',town='Plettenberg Bay',venue='Bramon Wine Estate',venue_address='Plot 9 of Farm 302, The Crags, Plettenberg Bay',price_from='R280',notes='Watershed summer concert among the vines (Beating Hearts Tour). R280 on Quicket.')
_q19('406449','/events/406449-watershed-live-at-seeplaas-groot-brak/','1016435_0.png',-34.0655823,22.2032013,title='Watershed LIVE at SeePlaas, Groot Brak',category='concert',start_date='2027-01-03',time='18:00-21:00',town='Groot Brak',venue='SeePlaas Venue',venue_address='Plot 60, Ottorust, Great Brak River',price_from='R280',notes='Watershed summer evening concert at SeePlaas with sea views. R280 on Quicket.')
_q19('314660','/events/314660-simola-sunset-wine-walk-sip-into-the-new-year/','1016728_0.png',-34.00522,23.03852,title='Simola Sunset Wine Walk – Sip into the New Year!',category='nature',start_date='2027-01-02',time='17:30-19:30',town='Knysna',venue='Simola Hotel, Country Club & Spa',venue_address='1 Old Cape Road, Knysna',price_from='R195',notes='5 km sunset wine walk with 4 wine stops; check-in 17:30, walk starts 18:30. R195-R320 on Quicket.')
_q19('405371','/events/405371-heroldsbaai-stranddiens-sokkie-27-nov/','1011512_0.png',-33.9613838,22.48483,title='Heroldsbaai Stranddiens: Sokkie (fundraiser)',category='community',start_date='2026-11-27',time='18:30-21:30',town='George',venue='George-Bergsig gemeente',venue_address='4th St & Meyer St, Loerie Park, George',price_from='R80',notes='Sokkie evening in aid of Heroldsbaai Stranddiens outreach (school Gr 8-12 age group per listing). R80 on Quicket.')
_q19('401871','/events/401871-rock-4-ladies-of-rock-with-ndine/','1001167_0.jpeg',-34.1620331,24.8150387,title='Rock 4 – Ladies of Rock with Nádine',category='concert',start_date='2026-12-19',time='20:00-22:30',town='St Francis Bay',venue='St Francis Links Clubhouse',venue_address='Jack Nicklaus Drive, St Francis Bay',price_from='R300',notes='Tribute to female rock legends (Tina Turner, Stevie Nicks, Joan Jett, Blondie, Pink and more). R300 on Quicket.')
_q19('392817','/events/392817-comedian-schalk-bezuidenhout/','0973083_0.jpeg',-34.1620331,24.8150387,title='Comedian Schalk Bezuidenhout at St Francis Links',category='arts',start_date='2026-12-20',time='20:00-22:00',town='St Francis Bay',venue='St Francis Links Clubhouse',venue_address='Jack Nicklaus Drive, St Francis Bay',price_from='R300',notes='Stand-up comedy by Schalk Bezuidenhout. R300 on Quicket.')
_q19('402690','/events/402690-amira-willighagen/','1003702_0.jpeg',-34.1620331,24.8150387,title='Amira Willighagen – An evening of classical elegance (St Francis Links)',category='concert',start_date='2026-12-01',time='18:30-22:00',town='St Francis Bay',venue='St Francis Links Clubhouse',venue_address='Jack Nicklaus Drive, St Francis Bay',price_from='R550',notes='Classical vocal evening with Amira Willighagen. R550 on Quicket.')
_q19('390714','/events/390714-kids-christmas-party/','0966345_0.jpeg',-34.1620331,24.8150387,title='Kids Christmas Party – The Kids Rock Christmas Edition (St Francis Links)',category='festive',start_date='2026-12-23',time='09:30-15:00',town='St Francis Bay',venue='St Francis Links',venue_address='Jack Nicklaus Drive, St Francis Bay',price_from='R250',notes="Kids' Christmas party at St Francis Links, 09:30-15:00. R250 on Quicket.")
_q19('333348','/events/333348-jingle-ballz/','0981321_0.jpeg',-33.9162941,25.0268116,title='Jingle Ballz – Timothy Kieswetter comedy special (Gamtoos Ferry Hotel)',category='arts',start_date='2026-12-16',time='19:00-22:00',town='Jeffreys Bay',venue='Gamtoos Ferry Hotel',venue_address='Loerie Road R102, Gamtoos Valley',price_from='R250',notes="Christmas comedy special 'Jou Vakansie Oorlewingsgids' (Afrikaans). R250 on Quicket.")
_q19('406870','/events/406870-carols-by-candlelight-at-riverside-estate/','1017780_0.jpeg',-34.0184021,18.3622379,title='Carols by Candlelight at Riverside Estate, Hout Bay',category='concert',start_date='2026-12-05',time='18:00-22:00',town='Cape Town',venue='Riverside Estate',venue_address='Hout Bay, Cape Town',price_from='R150',notes='Annual carols on the lawns of Riverside Estate led by professional artists. R150 and a free ticket type on Quicket.')
_q19('404861','/events/404861-a-festival-of-nine-lessons-and-carols-with-vox-2026/','1019277_0.png',-33.9148979,18.41802,title='A Festival of Nine Lessons and Carols with VOX (2026)',category='concert',start_date='2026-12-06',time='11:00-12:15',town='Cape Town',venue="St Andrew's Presbyterian Church",venue_address='Cape Town',price_from='Free',notes='Traditional Nine Lessons and Carols service with the VOX choir. Free ticket on Quicket.')
_q19('404502','/events/404502-carols-cberg-2026/','1019984_0.jpeg',-34.0478325,18.4295139,title='Carols @ Cberg 2026',category='community',start_date='2026-12-06',time='16:30-19:30',town='Cape Town',venue='Common Ground Church Constantiaberg',venue_address='Constantia, Cape Town',price_from='Free',notes='Carol singing and community Christmas gathering, two sessions. Free ticket on Quicket.')
_q19('406824','/events/406824-christmas-spectacular-cape-town-2026/','1017550_0.jpeg',-33.8956032,18.506609,title='Christmas Spectacular Cape Town 2026 (Hillsong Century City)',category='concert',start_date='2026-12-12',time='17:00-18:30',town='Cape Town',venue='Hillsong Church, Century City',venue_address='Century City, Cape Town',price_from='R80',notes="Hillsong's Christmas Spectacular production. R80-R250 on Quicket.",end_date='2026-12-13')
_q19('406834','/events/406834-christmas-spectacular-homecoming/','1017623_0.jpeg',-33.8692322,18.5045776,title="Christmas Spectacular 'Homecoming' (Legacy Church Milnerton)",category='community',start_date='2026-12-06',time='08:30-21:00',town='Cape Town',venue='Legacy Church Milnerton',venue_address='Milnerton, Cape Town',price_from='Free',notes='Family Christmas show at Legacy Church, three sessions (08:45, 10:30, 18:00). Free tickets via Quicket.')
_q19('405896','/events/405896-dinner-for-one-a-christmas-performance-at-the-cape-town-club/','1018772_0.png',-33.9245644,18.4183235,title='Dinner for One: A Christmas Performance at The Cape Town Club',category='arts',start_date='2026-12-15',time='18:00-23:00',town='Cape Town',venue='The Cape Town Club (Pelagos Gardens)',venue_address='Cape Town',price_from='R380',notes='Live performance of Dinner for One with Christmas-themed music. R380 on Quicket.')
_q19('406614','/events/406614-arno-carstens-albert-frost-live-at-lourensford/','1017693_0.jpeg',-34.071907,18.88862,title='Arno Carstens & Albert Frost LIVE at Lourensford',category='concert',start_date='2026-12-16',time='17:00-21:30',town='Somerset West',venue='Lourensford Wine Estate',venue_address='Somerset West',price_from='R320',notes='Double-header concert at Lourensford Wine Estate. R320 on Quicket.')
_q19('406485','/events/406485-watershed-live-at-the-loft-hout-bay/','1016516_0.jpeg',-34.05565,18.34717,title='Watershed LIVE at The Loft, Hout Bay',category='concert',start_date='2026-12-22',time='18:00-22:00',town='Cape Town',venue='The Loft',venue_address='Hout Bay, Cape Town',price_from='R290',notes="Watershed's Beating Hearts Tour at The Loft. R290 on Quicket.")
_q19('406880','/events/406880-arno-carstens-african-sunrise-tour-live-at-the-loft/','1017811_0.jpeg',-34.0550346,18.34742,title='Arno Carstens – African Sunrise Summer Tour at The Loft, Hout Bay',category='concert',start_date='2027-01-02',time='18:00-22:00',town='Cape Town',venue='The Loft',venue_address='Hout Bay, Cape Town',price_from='R200',notes="Arno Carstens' African Sunrise Summer Tour. R200-R220 on Quicket.")
_q19('406620','/events/406620-outlawz-festival-cape-town/','1016906_0.jpeg',-33.9260445,18.4280586,title='Outlawz Festival: Cape Town (Castle of Good Hope)',category='festival',start_date='2026-12-29',time='14:00-02:00',town='Cape Town',venue='Castle of Good Hope',venue_address='Cape Town',price_from='R300',notes='One-day festival at the Castle of Good Hope. R300-R600 on Quicket.',end_date='2026-12-30')
_q19('398479','/events/398479-everybody-loves-sundays-cpt-27-december/','1007379_0.png',-33.91685,18.4650249,title='Everybody Loves Sundays – Cape Town (27 Dec, Colorbox Studios)',category='festival',start_date='2026-12-27',time='13:00-22:00',town='Cape Town',venue='Colorbox Studios',venue_address='3 Industry Street, Cape Town',price_from='R149',notes='Deep, soulful and Afro house dance day, 13:00-22:00. R149-R299 on Quicket.')
_q19('398481','/events/398481-cape-palooza-where-you-belong-cpt-29-december-2026/','1010127_0.png',-33.93018,18.45851,title='Cape Palooza: Where You Belong (29 Dec, Terrace Rooftop)',category='festival',start_date='2026-12-29',time='13:00-22:00',town='Cape Town',venue='The Terrace Rooftop',venue_address='Salt River, Cape Town',price_from='R99',notes='Giant games, tattoo station, food and music on a rooftop. R99-R199 on Quicket.')
_q19('299744','/events/299744-i-love-cy-park-festival-2026/','1016865_0.png',-33.89142,18.627449,title='I LOVE CY Park Festival 2026',category='festival',start_date='2026-12-06',time='13:00-19:00',town='Cape Town',venue='Jack Muller & Danie Uys District Park',venue_address='Cape Town',price_from='R175',notes="'Summer in the Suburbs' park festival, 14:00-19:00. R175 on Quicket.")
_q19('406504','/events/406504-new-years-eve-champagne-supernova-culture-wine-bar/','1016786_0.png',-33.92139,18.41833,title="New Year's Eve: Champagne Supernova @ Culture Wine Bar",category='festive',start_date='2026-12-31',time='20:00-02:00',town='Cape Town',venue='Culture Wine Bar',venue_address='Cape Town',price_from='R950',notes='NYE night at Culture Wine Bar from 20:00. R950 on Quicket.',end_date='2027-01-01')
_q19('389984','/events/389984-the-midnight-shakedown-nye-2026/','1017541_0.png',-34.1933937,18.43201,title="The Midnight Shakedown – NYE 2026 (Simon's Town)",category='festival',start_date='2026-12-31',time='19:00-02:00',town='Cape Town',venue='The Hickory Shack',venue_address="Simon's Town, Cape Town",price_from='R750',notes="New Year's Eve party at The Hickory Shack, Simon's Town. R750-R850 on Quicket.",end_date='2027-01-01')
_q19('407250','/events/407250-arno-carstens-african-sunrise-hermanus/','1019272_0.jpeg',-34.4237061,19.1971378,title='Arno Carstens – African Sunrise at Sandbaai Saal, Hermanus',category='concert',start_date='2026-12-30',time='18:00-20:00',town='Hermanus',venue='Sandbaai Saal',venue_address='Sandbaai, Hermanus',price_from='R220',notes='Arno Carstens concert in Sandbaai. R220-R300 on Quicket.')
_q19('406946','/events/406946-albert-frost-dan-patlansky-live/','1018022_0.jpeg',-34.42269,19.4738636,title='Albert Frost & Dan Patlansky live at Stanford Hills',category='concert',start_date='2026-12-20',time='15:00-20:00',town='Stanford',venue='Stanford Hills Estate',venue_address='Stanford',price_from='R300',notes='Stanford Hills Sunset Sessions with Albert Frost and Dan Patlansky. R300 on Quicket.')
_q19('406446','/events/406446-watershed-live-at-stanford-hills/','1016428_0.png',-34.42269,19.4738636,title='Watershed LIVE at Stanford Hills',category='concert',start_date='2026-12-21',time='16:00-20:00',town='Stanford',venue='Stanford Hills',venue_address='Stanford',price_from='R180',notes='Watershed afternoon concert at Stanford Hills. R180-R320 on Quicket.')
_q19('406626','/events/406626-arno-carstens-albert-frost-live-at-daisy-jones/','1017547_0.jpeg',-33.8827248,18.8471012,title='Arno Carstens & Albert Frost LIVE at The Daisy Jones, Stellenbosch',category='concert',start_date='2026-12-13',time='13:00-17:00',town='Stellenbosch',venue='The Daisy Jones, Summerhill Wines',venue_address='R44, Stellenbosch',price_from='R220',notes='Double-header concert. R220-R260 on Quicket.')

# Other sources, refresh 9 Nov 2026
_PT="https://www.plett-tourism.co.za/events/mto-trails-tsitsikamma-trail-runs-2026/"
add(title="MTO Trails Tsitsikamma Trail Runs at Covie (21 / 10 / 5 km)",category="funrun",start_date="2026-11-22",time="08:00 (21 km), 08:15 (10 km), 08:20 (5 km)",town="Nature's Valley",
    venue="Covie Church Hall",venue_address="Covie, Nature's Valley Road",price_from="R100",ticket_url=_PT,source_url=_PT,source_name="Plett Tourism",alt_sources=[_KD],
    _img="https://www.plett-tourism.co.za/wp-content/uploads/2026/10/mto-trail-runs.jpg",
    notes="Three routes on the Tsitsikamma Hiking Trail and Covie trail network: 21 km Honey Badger, 10 km Caracal, 5 km Blue Duiker fun run/walk. Entries from R100 online (5 km junior) up to R350 (21 km). Food on sale from the Covie community. Organiser: Muddy Foot Adventures, 082 925 7885.")
_VMB="https://visitmosselbay.co.za/event/"
add(title="Create a Christmas Wreath – Kids (Umhlaba Pottery)",category="arts",start_date="2026-11-14",time="10:00-12:00",town="Mossel Bay",
    venue="Umhlaba Pottery",venue_address="11 Kloof Street, Mossel Bay",price_from="R250",ticket_url=_VMB+"create-a-christmas-wreath-kids/",source_url=_VMB+"create-a-christmas-wreath-kids/",source_name="Visit Mossel Bay (tourism calendar)",
    _img="https://visitmosselbay.co.za/wp-content/uploads/2026/10/856463211_1579054920928876_663740557721215794_n.webp",
    notes="Hands-on Christmas craft morning where kids design, decorate and paint their own wreath. Booking essential, spaces limited. From R250. studio@umhlabapottery.co.za, 084 868 2114.")
for _d in ["2026-11-14","2026-11-28","2026-12-12","2026-12-19"]:
    add(title="Historic Walking Tour of Mossel Bay",category="nature",start_date=_d,time="09:00-13:00 (meet 08:45)",town="Mossel Bay",
        venue="Diaz Museum car park",venue_address="1 Market Street, Mossel Bay",price_from="R320",ticket_url=_VMB+"historic-walking-tour-of-mossel-bay/2026-11-14/",source_url=_VMB+"historic-walking-tour-of-mossel-bay/2026-11-14/",source_name="Visit Mossel Bay (tourism calendar)",
        _img="https://visitmosselbay.co.za/wp-content/uploads/2026/11/heritage-tour.webp",
        notes="Guided 3-4 hour heritage walk (Diaz Museum Complex, historic downtown, The Point and lighthouse, St Blaize Cave, High Street). R320 per person; moderate fitness needed. Organiser: South Cape Promotions, 066 227 6485. Listed dates: 14 and 28 Nov, 12 and 19 Dec.")
add(title="The $10M Swing (Fancourt, 17th hole Montagu course)",category="sport",start_date="2026-12-09",time="",town="George",
    venue="Fancourt Golf Club (Montagu course)",venue_address="Montagu Drive, Fancourt, George",source_url=_KD,source_name="Knysna Diary",
    notes="One-shot-for-$10M event on the 17th hole of the Montagu Course under tournament conditions, over a water hazard from 165+ yards, with South African and world icons stepping up.")
add(title="Plett Chill Out (4th edition)",category="festival",start_date="2026-12-12",time="",town="Plettenberg Bay",
    venue="New Horizons Sports Ground",venue_address="New Horizons, Plettenberg Bay",source_url=_KD,source_name="Knysna Diary",
    notes="Food stalls, VIP tented area, bar and chill-out zone with funky tunes and tshisanyama.")
add(title="George TENS 2026 (rugby, netball and music festival)",category="sport",start_date="2026-12-11",end_date="2026-12-13",time="",town="George",
    venue="Outeniqua Stadium",venue_address="Outeniqua Park, George",source_url=_KD,source_name="Knysna Diary",
    notes="6th edition: weekend of rugby, netball, music and festival vibes with live entertainment for all ages.")
add(title="To Hell & Back MTB stage race (32nd)",category="sport",start_date="2026-11-20",end_date="2026-11-21",time="",town="Oudtshoorn",
    venue="Gamkaskloof Nature Reserve (The Hell)",venue_address="Gamkaskloof, Swartberg",source_url=_KD,source_name="Knysna Diary",
    notes="South Africa's first MTB stage race, riding the historic Gamkaskloof road, with an overnight stop in The Hell.")
_SF="https://www.food-blog.co.za/gardenroute/a-christmas-feast-in-the-heart-of-plettenberg-bay-at-the-sanctuary-restaurant/"
add(title="Family Style Christmas Lunch at The Sanctuary Restaurant (Plett Quarter Hotel)",category="festive",start_date="2026-12-25",time="12:30-16:00",town="Plettenberg Bay",
    venue="The Sanctuary Restaurant, Plett Quarter Hotel",venue_address="Main Street, Plettenberg Bay",price_from="R945 pp",ticket_url=_SF,source_url=_SF,source_name="FoodBlog Garden Route",
    notes="Canapés, Harvest Table starters, one plated main (citrus-roasted gammon, herb-infused leg of lamb, roasted chicken patissier or mustard-crusted beef fillet), festive dessert buffet and a glass of bubbly on arrival. R945 per person, under-16s R450. Full prepayment required: 044 004 0279, plettqsanctuary@lionroars.com.")
_AS="https://asoka.za.com/new-years-eve/"
add(title="New Year's Eve 2026 at ASOKA (4-course dinner and music)",category="festive",start_date="2026-12-31",time="",town="Cape Town",
    venue="ASOKA Restaurant, Bar & Lounge",venue_address="68 Kloof Street, Gardens, Cape Town",price_from="R2,750 pp",ticket_url=_AS,source_url=_AS,source_name="ASOKA (official site)",
    notes="4-course set dinner with electro-jazz by a collective of musicians and house music by January One. R2,750 per person. Bookings: info@asoka.za.com, 021 422 0909.")

# ---------------- Venue watchlist check 9 Nov 2026 (Celebratio, Webtickets, Toodoo, ShowMe Plett, Marriott/Protea, George Herald arts calendar) ----------------
add(title="Klassieke Klein Karoo Kersfees-konsert 2026",category="concert",start_date="2026-12-05",time="19:30 (food & wine stalls from 18:00)",town="Oudtshoorn",
    venue="Celebratio",venue_address="Celebratio, outside Oudtshoorn",price_from="R290",ticket_url="https://www.celebratio.co.za",
    source_url="https://celebratio.co.za/klassieke-klein-karoo-kersfees-2026/klassieke-klein-karoo-kersfees-konsert-2026",source_name="Celebratio (official site)",
    alt_sources=["https://www.diehoorn.com/musiek/klassieke-klein-karoo-kersfees-spog-met-top-name-in-die-bedryf/"],
    notes="Tenors Jannie Moolman and Louis Loock and soprano Lynelle Kenned with a classical orchestra under Paul Loeb van Zuilenburg: Christmas carols, classical hits and a singalong. Enquiries: Marita Meyer 082 335 6059.")
add(title="George Picnic Fiesta – Summer Edition (moved from 12 Dec)",category="festival",start_date="2027-02-20",time="12:00",town="George",venue="Olympia Skool",price_from="R150",
    ticket_url="https://www.webtickets.co.za/v2/event.aspx?itemid=1604927894",source_url="https://www.webtickets.co.za/v2/event.aspx?itemid=1604927894",source_name="Webtickets",alt_sources=[],
    notes="Picnic-style day of live music, DJs and dancing (bring cooler box and camping chairs). Originally 12 December 2026; the Webtickets page now shows the new date, Saturday 20 February 2027, 12:00, at Olympia Skool, George (checked 21 Dec 2026).")
_BL=dict(town="George",venue="Die Bush Lapa (Herold's Bay Eco Resort)",venue_address="Herold's Bay Eco Resort, Oubaai Road, Herold's Bay, George",lat=-34.050556,lng=22.3975,geo_source="nominatim (Herolds Bay village)")
_BLU="https://www.webticket.co.za/v2/event.aspx?itemid=1606794270"
for _d,_a in [("2026-12-13","Roan Ash"),("2026-12-14","Sunset Sweatshop"),("2026-12-15","Jan Rhaap & Andriette Norman"),("2026-12-16","Kurt Darren"),("2026-12-18","Francois van Coke"),
              ("2026-12-19","Jeremy Loops"),("2026-12-20","Riaan Benade"),("2026-12-21","Steve Hofmeyr"),("2026-12-22","Juan Boucher"),("2026-12-23","Matthew Mole"),
              ("2026-12-26","Eloff"),("2026-12-27","Jan Blohm"),("2026-12-28","Jan Blohm"),("2026-12-29","Elandre"),("2026-12-30","Appel"),("2026-12-31","Spoegwolf (New Year's Eve)")]:
    add(title="%s live at Die Bush Lapa (Desember Musiekfees)"%_a,category="concert",start_date=_d,time="18:00",price_from="R280",ticket_url=_BLU,source_url=_BLU,source_name="Webtickets",alt_sources=[],
        notes="Night of Die Bush Lapa's December Musiekfees line-up. The Webtickets page lists the series 'from 13 Dec 2026 18:00, from R280'; per-night start times and prices are not listed, so check with the venue.",**_BL)
_SO=[d for d in _weekly({1},start="2026-11-03",end="2026-12-31")]
add(title="Tuesday Ribs & Live Music at Sol Fire",category="concert",start_date=_SO[0],end_date=_SO[-1],occurrences=_SO,recurrence="Every Tuesday, 17:00-21:00",time="17:00-21:00",
    town="Plettenberg Bay",venue="Sol Fire",venue_address="1 Perestrello Street, Plettenberg Bay",price_from="",ticket_url="https://www.solkitchen.co.za/",
    source_url="https://showme.co.za/plett/event/tuesday-ribs-live-music-at-sol-fire/",source_name="ShowMe Plettenberg Bay",alt_sources=["https://www.solkitchen.co.za/"],
    notes="Sticky pork ribs special with live music by local musicians every Tuesday 3 Nov to 31 Dec 2026. Price not listed (contact the restaurant); bookings recommended: solkitchenplett@gmail.com.")
add(title="Christmas Lunch Buffet at Fairway Terrace Restaurant (Protea Hotel George King George)",category="festive",start_date="2026-12-25",time="",town="George",
    venue="Fairway Terrace Restaurant, Protea Hotel George King George",venue_address="Protea Hotel by Marriott George King George, George",price_from="R695 pp",
    ticket_url="https://www.morecravings.com/nl/george/venues/fairway-terrace-restaurant",source_url="https://www.morecravings.com/nl/george/venues/fairway-terrace-restaurant",source_name="Marriott MoreCravings (hotel offers)",alt_sources=["https://visitgeorge.co.za/christmas-lunch-protea-hotels-by-marriott/"],
    notes="Festive lunch buffet with a complimentary glass of bubbly. Adults R695, children 4-12 R348, under 3 free (one free child per paying adult). Book: Protea.kinggeorge@marriott.com or 044 874 7659.")
add(title="Nianell live in Sedgefield",category="concert",start_date="2026-11-20",time="18:00",town="Sedgefield",venue="NG Kerk Sedgefield",venue_address="",price_from="R190",
    ticket_url="https://www.toodoo.co.za/nianell-live-in-sedgefield/",source_url="https://www.toodoo.co.za/nianell-live-in-sedgefield/",source_name="toodoo.co.za",alt_sources=[],
    notes="Pancakes and juices before the show, prizes to be won.")
add(title="SAM Charity Shop Festive Decoration Sale",category="community",start_date="2026-12-12",time="09:00-12:30",town="Sedgefield",venue="SAM Charity Shop",
    venue_address="Shop 10, 4 Swallow Drive (opposite Sotheby's), Sedgefield",price_from="Free entry",ticket_url="",
    source_url="https://www.toodoo.co.za/sam-charity-shop-festive-decoration-sale/",source_name="toodoo.co.za",alt_sources=[],
    notes="Pre-loved Christmas decorations and seasonal goodies sold outside the shop (weather permitting) in aid of a local charity. Donations/collections: Jenny 082 452 1737.")
add(title="The Music of Bee Gees and Friends (Vernon Ericson Barnard)",category="concert",start_date="2026-12-11",time="19:00 (doors 18:00)",town="George",venue="The Market Community Theatre",
    venue_address="Market Street, George",price_from="R120",ticket_url="https://www.webtickets.co.za/v2/event.aspx?itemid=1607834971",
    source_url="https://www.georgeherald.com/Entertainment/Article/eyes-on-arts-upcoming-entertainment-highlights-in-george-and-surrounds-202611050156",source_name="George Herald (Eyes on arts)",
    alt_sources=["https://www.webtickets.co.za/v2/event.aspx?itemid=1607834971"],
    notes="Bookings and enquiries: Heather 072 369 3304. Tickets on Webtickets.",
    lat=-33.961403,lng=22.456679,geo_source="event page")

# ---------------- Running-club races (added 9 Nov 2026 for the profile club picker; hosts per RunningCalendar organiser pages) ----------------
_RC="https://runningcalendar.co.za/events/"
add(title="Hartenbos Drawwers Aand Kersdraffie (10 km & 4 km fun run/walk)",category="funrun",start_date="2026-12-23",time="18:00",town="Mossel Bay",venue="Bayview Park",venue_address="Bayview, Mossel Bay",lat=-34.13582,lng=22.100613,geo_source="event page",
    price_from="R50",ticket_url="https://entrytickets.net/kersdraffie",source_url=_RC+"hartenbos-drawwers-aand-kersdraffie",source_name="RunningCalendar.co.za",alt_sources=["https://runningcalendar.co.za/organisers/hartenbos-drawwers"],
    notes="Evening Christmas 'draffie' (jog) hosted by Hartenbos Drawwers: 10 km road race and 4 km fun run/walk, both 18:00. Entries open online: 10 km R145, 4 km R50, ASA temporary licence R50 for unlicensed runners (online entries close 18 Dec, 12:00).")
add(title="Dotsure race, George (21.1 / 10 / 5 km)",category="funrun",start_date="2027-01-23",time="06:00",town="George",venue="Outeniqua Park Rugby Stadium",venue_address="Outeniqua Park Rugby Stadium, George",
    price_from="",ticket_url="",source_url=_RC+"dotsure",source_name="RunningCalendar.co.za",alt_sources=["https://runningcalendar.co.za/organisers/outeniqua-harriers"],
    notes="Outeniqua Harriers race: half marathon, 10 km and 5 km road races, all starting 06:00. Entry fees not published yet.")
add(title="Doodskis Berg Half Marathon, Albertinia (21.1 & 10 km)",category="funrun",start_date="2027-02-20",time="06:30",town="Albertinia",venue="Albertinia Golf Club",venue_address="Golf Club, Albertinia",
    price_from="",ticket_url="",source_url=_RC+"doodskis-berg",source_name="RunningCalendar.co.za",alt_sources=["https://runningcalendar.co.za/organisers/32gi"],
    notes="32Gi Running Club SWD race: half marathon and 10 km road race from the golf club, 06:30. Entry fees not published yet.")
add(title="Stor-Age Edgemead 10 km Classic (10 km & 5 km fun run)",category="funrun",start_date="2026-11-14",time="06:30 (5 km 07:15)",town="Cape Town",venue="Edgemead High School",venue_address="Edgemead High School, Edgemead, Cape Town",lat=-33.872557,lng=18.551191,geo_source="event page",
    price_from="R110",ticket_url="https://www.entryninja.com/events/84462-edgemead-10km-classic",source_url=_RC+"edgemead-classic",source_name="RunningCalendar.co.za",alt_sources=["https://runningcalendar.co.za/organisers/edgemead-runners"],
    notes="Edgemead Runners' 10 km road race (06:30) with a 5 km fun run (07:15). Entry R110, juniors R60. RunningCalendar lists the event as sold out.")
_PAC=_weekly({3},start="2026-11-05",end="2026-12-31")
add(title="Plett Athletics Club Thursday club run (3 / 5 / 8 km)",category="funrun",start_date=_PAC[0],end_date=_PAC[-1],occurrences=_PAC,recurrence="Every Thursday, 17:15",time="17:15",town="Plettenberg Bay",
    venue="Plettenberg Bay Ski Boat Club",venue_address="Central Beach, Plettenberg Bay",price_from="",ticket_url="",
    source_url="https://showme.co.za/plett/event/join-plett-athletics-club-every-thursday/",source_name="ShowMe Plettenberg Bay",alt_sources=["https://www.plettskiboatclub.co.za/"],
    notes="Friendly weekly club run along the Plett coastline, about 3, 5 or 8 km; runners and walkers of all levels and visitors welcome. Start time may vary seasonally, so confirm with the club (Byron, 082 783 3138). Listed 5 Nov to 31 Dec 2026.",club_only=True)

# Outeniqua Harriers weekly time trial (confirmed 22 Nov 2026 on the club's official Strava page)
_OH=_dates("2026-11-25",HORIZON,[WED])
add(title="Outeniqua Harriers Topgear Time Trial (Wednesdays)",category="funrun",start_date=_OH[0],end_date=_OH[-1],occurrences=_OH,
    recurrence="Every Wednesday, 17:45",time="17:45",town="George",
    venue="George Methodist Church parking (Plantation Road)",
    venue_address="8 Plantation Road, Heatherlands, George",
    price_from="",ticket_url="",
    source_url="https://www.strava.com/clubs/211662",
    source_name="Outeniqua Harriers club page on Strava (official)",
    alt_sources=["https://georgemethodist.co.za/?page_id=1136"],
    notes="Weekly Topgear time trial, listed on the club's official Strava page: every Wednesday evening at 17:45, starting from the parking at the Methodist Church in Plantasie (George Methodist Church, 8 Plantation Road, Heatherlands). Everyone welcome. The club's own website (outeniquaharriers.co.za) did not load when checked. Distances are not published on the Strava page.",
    club_only=True)

# Still Bay / Stilbaai — local tourism listings (My Stilbaai), Nov–Dec 2026
add(title="Desmond Wells ‘Back to the 80’s Party’ @ Rijké (NSRI fundraiser)",category="concert",start_date="2026-11-21",
    town="Still Bay",venue="Rijké",venue_address="blombos road, Jongensfontein, Still Bay",price_from="R150",
    source_url="https://mystilbaai.co.za/events/",source_name="My Stilbaai",
    notes="Back to the 80’s party at Rijké in aid of NSRI. Bookings by phone 072 248 1006 (listed on My Stilbaai events).",
    lat=-34.40463,lng=21.343124,geo_source="known venue")
add(title="Kerskonsert @ Rijké (NG Kerk Band)",category="concert",start_date="2026-12-01",time="18:00",
    town="Still Bay",venue="Rijké",venue_address="blombos road, Jongensfontein, Still Bay",
    source_url="https://mystilbaai.co.za/events/",source_name="My Stilbaai",
    notes="Christmas concert with the NG Kerk Band. Bookings by phone 076 300 3638 (My Stilbaai events).",
    lat=-34.40463,lng=21.343124,geo_source="known venue")
add(title="Die Mooi Mark @ Stilbaai Gemeenskapsaal",category="market",start_date="2026-12-15",end_date="2026-12-17",
    occurrences=["2026-12-15","2026-12-16","2026-12-17"],town="Still Bay",venue="Stilbaai Gemeenskapsaal",
    source_url="https://mystilbaai.co.za/events/",source_name="My Stilbaai",
    notes="Three-day market at the Stilbaai community hall. Info 082 458 8517 (My Stilbaai events).")
add(title="Voedsel & Wynfees @ Stilbaai Gemeenskapsaal",category="festival",start_date="2026-12-18",end_date="2026-12-19",
    time="16:00–20:00",occurrences=["2026-12-18","2026-12-19"],town="Still Bay",venue="Stilbaai Gemeenskapsaal",
    price_from="R250",source_url="https://mystilbaai.co.za/events/",source_name="My Stilbaai",
    notes="Food and wine festival at the Stilbaai community hall, 16:00–20:00. R250pp (My Stilbaai events).")
add(title="Anything that Floats (charity float, Hulle by die See slipway)",category="community",start_date="2026-12-27",time="14:00",
    town="Still Bay",venue="Hulle by die See slipway",source_url="https://mystilbaai.co.za/events/",source_name="My Stilbaai",
    notes="Charity float event from the Hulle by die See slipway. Info 082 457 1135 (My Stilbaai events).")



# Still listed on mystilbaai.co.za/events (checked 19 Nov 2026). It was in the
# 9 Nov dataset but lived only in events.json, so the rebuild dropped it.
_bf=_dates("2026-11-14",HORIZON,[SAT,SUN])
add(title="Barefoot Market (Stilbaai West)",category="market",start_date=_bf[0],end_date=_bf[-1],occurrences=_bf,
    recurrence="Every Saturday and Sunday, 08:00–15:00",time="08:00–15:00",town="Still Bay",
    venue="Barefoot Market",venue_address="GK & Waterblom Drive, along the Goukou River, Stilbaai West",
    price_from="",ticket_url="",source_url="https://mystilbaai.co.za/events/",source_name="My Stilbaai",
    notes="Weekend market along the Goukou River (Stilbaai West). Sat & Sun 08:00–15:00. Info 083 988 1811 (My Stilbaai).",
    lat=-34.37,lng=21.41,geo_source="tourism listing")

add(title="Kan Jy Dans: Community Culture Showcase & Cypher",category="arts",start_date="2026-12-12",time="18:00",
    town="Cape Town",venue="The Novalis Ubuntu Institute",venue_address="Wetton Road, Wynberg, Cape Town",
    price_from="",ticket_url="https://www.quicket.co.za/events/397959-kan-jy-dans-community-culture-showcase-cypher/#tickets",
    source_url="https://www.quicket.co.za/events/397959-kan-jy-dans-community-culture-showcase-cypher/",source_name="Quicket",
    notes="Arts & Culture showcase and cypher at the Novalis Ubuntu Institute (listed on Quicket).",
    lat=-34.0078354,lng=18.480423,geo_source="event page")

# ---------------- Weekly refresh 19 Nov 2026 ----------------
# Hand-checked on the source URL the same day. Nothing invented.

add(title="Gospel Afternoon (16 Days of Activism launch)",category="community",start_date="2026-11-22",time="16:00-18:00",
    town="Mossel Bay",venue="Mossel Bay Town Hall",venue_address="101 Marsh Street, Mossel Bay",
    price_from="Free entry",ticket_url="",source_url="https://visitmosselbay.co.za/event/gospel-afternoon-in-mossel-bay-townhall/",
    source_name="Visit Mossel Bay (tourism calendar)",
    notes="Free gospel afternoon in the town hall, the official launch of Mossel Bay's 2026 16 Days of Activism for No Violence against Women and Children programme.")

add(title="Homecoming Celebration (music, poetry and storytelling)",category="arts",start_date="2026-11-27",time="18:00",
    town="Mossel Bay",venue="Searles Manor",venue_address="64 Bland Street, Mossel Bay",
    price_from="",ticket_url="",source_url="https://www.georgeherald.com/Whatson",source_name="George Herald (What's On)",
    notes="An evening of music, poetry and storytelling at Searles Manor, with Walter Blaq, Mof-Cando, Petronel Baard, Hakkiesdraad Hartman, Ashley Neriman and Mathopi Lethoba, plus food and wine. Tickets: Blaq on 083 520 3307.")

add(title="Glenhoff Steam & Beer Express (Atlantic Rail)",category="community",start_date="2026-11-28",time="09:00-12:00",
    town="Hartenbos",venue="Hennie's Hartenbos (old train station)",venue_address="Port Natal Avenue, Hartenbos",
    price_from="",ticket_url="",source_url="https://visitmosselbay.co.za/event/glenhoff-steam-beer-express-with-atlantic-rail/",
    source_name="Visit Mossel Bay (tourism calendar)",
    notes="Special Steam & Beer Express trip between Die Stasie Hartenbos and Santos Express on 28 November (separate from the regular December Atlantic Rail trips). The listing mentions a group beer offer; ticket price not published on the page.")

add(title="Ceramic and painting exhibition (Minda du Plessis, Kobus Spies)",category="arts",start_date="2026-12-03",end_date="2026-12-05",
    time="10:00-18:00 (10:00-13:00 on 5 Dec)",occurrences=["2026-12-03","2026-12-04","2026-12-05"],
    town="Mossel Bay",venue="Village on Sea",venue_address="1 Kapokbos Street, Heiderand, Mossel Bay",
    price_from="",ticket_url="",source_url="https://visitmosselbay.co.za/event/an-art-exhibition/",
    source_name="Visit Mossel Bay (tourism calendar)",
    notes="Ceramic art exhibition by Minda du Plessis, with paintings by Kobus Spies and merchandise by Walter Battisse Co. Times: 10:00-18:00 on 3 and 4 Dec; 10:00-13:00 on 5 Dec.")

add(title="Christmas Market at Johnson's Post",category="market",start_date="2026-12-05",time="08:00-17:00",
    town="Mossel Bay",venue="Johnson's Post, Voëlvlei",venue_address="Johnson's Post, Voëlvlei, Mossel Bay",
    price_from="",ticket_url="",source_url="https://visitmosselbay.co.za/event/christmas-market-at-johnsons-post/",
    source_name="Visit Mossel Bay (tourism calendar)",
    notes="Festive market at Johnson's Post with baked goods, coffee, food, gifts, and the launch of a new summer drink with CP Roasters. Longer hours than the regular Saturday market.")

add(title="Big3 Community Street Market",category="market",start_date="2026-12-05",time="11:00-21:00",
    town="Mossel Bay",venue="Kwano Business Park",venue_address="Kwanonqaba, Mossel Bay",
    price_from="",ticket_url="",source_url="https://visitmosselbay.co.za/event/big3-street-market/",
    source_name="Visit Mossel Bay (tourism calendar)",
    notes="Community street market for local vendors, with music, food, art, culture and family-friendly entertainment.")

add(title="Millennium live at Die Kuiergat",category="concert",start_date="2026-12-19",time="20:00",
    town="Mossel Bay",venue="Die Kuiergat",venue_address="Mossel Bay",
    price_from="",ticket_url="https://www.quicket.co.za/events/408971-die-kuiergat-mosselbaai/#tickets",
    source_url="https://www.quicket.co.za/events/408971-die-kuiergat-mosselbaai/",source_name="Quicket",
    notes="Millennium live at Die Kuiergat (the Quicket listing title is only the venue name; the description names the act).")

add(title="Blame it on the musicals",category="musical",start_date="2026-12-04",time="18:00",
    town="George",venue="George Arts Theatre",venue_address="125 York Street, George Central, George",
    price_from="R120",ticket_url="https://www.webtickets.co.za/v2/event.aspx?itemid=1606849899",
    source_url="https://www.webtickets.co.za/v2/event.aspx?itemid=1606849899",source_name="Webtickets",
    lat=-33.955861,lng=22.457996,geo_source="event page",
    notes="Musical theatre show at George Arts Theatre.")

add(title="Scallywag live at Die Kuiergat",category="concert",start_date="2026-12-04",end_date="2026-12-05",
    time="20:00",occurrences=["2026-12-04","2026-12-05"],
    town="Mossel Bay",venue="Die Kuiergat",venue_address="Mossel Bay",
    price_from="R100",ticket_url="https://www.webtickets.co.za/v2/event.aspx?itemid=1607723629",
    source_url="https://www.webtickets.co.za/v2/event.aspx?itemid=1607723629",source_name="Webtickets",
    lat=-34.182263,lng=22.143666,geo_source="event page",
    notes="Two nights of live music, Friday 4 and Saturday 5 December, starting at 20:00. Tickets R100 per person.")

add(title="Stanley Grootboom & Hakkiesdraad Hartman",category="concert",start_date="2026-12-10",time="18:00",
    town="Knysna",venue="Old Jail Museum",venue_address="Knysna",
    price_from="",ticket_url="https://www.webtickets.co.za/v2/event.aspx?itemid=1607280458",
    source_url="https://www.webtickets.co.za/v2/event.aspx?itemid=1607280458",source_name="Webtickets",
    lat=-34.036013,lng=23.050935,geo_source="event page")


add(title="Ross Learmonth live at Mujo Bar & Restaurant",category="concert",start_date="2026-12-28",time="18:00",
    town="George",venue="Mujo Bar & Restaurant",venue_address="George",
    price_from="",ticket_url="https://www.webtickets.co.za/v2/event.aspx?itemid=1606196696",
    source_url="https://www.webtickets.co.za/v2/event.aspx?itemid=1606196696",source_name="Webtickets",
    lat=-33.971866,lng=22.490856,geo_source="event page",
    notes="Webtickets lists the venue as Mojo Bar & Restaurant in George; this is Mujo Bar & Restaurant.")

add(title="Jeremy Loops live in Plettenberg Bay",category="concert",start_date="2026-12-30",time="16:00",
    town="Plettenberg Bay",venue="Forest Gate Eco Estate",venue_address="Plettenberg Bay",
    price_from="R320",ticket_url="https://www.webtickets.co.za/v2/event.aspx?itemid=1607743557",
    source_url="https://www.webtickets.co.za/v2/event.aspx?itemid=1607743557",source_name="Webtickets",
    lat=-34.044555,lng=23.285909,geo_source="event page",
    notes="From R320, excluding a R25 booking fee, on Webtickets.")

add(title="Sokkie-Aand met Brandon Miles – Heroes Live",category="concert",start_date="2026-12-05",time="20:30",
    town="Cape Town",venue="Heroes Live",venue_address="Cape Town",
    price_from="",ticket_url="https://itickets.co.za/events/487827",
    source_url="https://itickets.co.za/events/487827",source_name="iTickets",
    notes="Live sokkie evening with Brandon Miles at Heroes Live.")

add(title="Spoegwolf live at Stanford Hills Estate",category="concert",start_date="2026-12-16",time="17:00",
    town="Stanford",venue="Stanford Hills Estate",venue_address="Stanford, Western Cape",
    price_from="",ticket_url="https://itickets.co.za/events/487716",
    source_url="https://itickets.co.za/events/487716",source_name="iTickets",
    notes="Spoegwolf live at Stanford Hills Estate (Stanford, Overberg). Listed on iTickets at 17:00.")

add(title="Carols by Candlelight at Harold Porter National Botanical Gardens",category="concert",start_date="2026-12-17",time="18:30",
    town="Kleinmond",venue="Harold Porter National Botanical Gardens",venue_address="Broadwith Road, Betty's Bay",
    price_from="R65",ticket_url="https://www.webtickets.co.za/v2/event.aspx?itemid=1580511893",
    source_url="https://www.webtickets.co.za/v2/event.aspx?itemid=1580511893",source_name="Webtickets",
    lat=-34.350833,lng=18.926944,geo_source="event page",
    notes="Carols by Candlelight in Betty's Bay (Harold Porter gardens). Webtickets prices R65-R160. Mapped to Kleinmond, the nearest Garden Route Events town.")

add(title="Studio 54 New Year's Eve Party at Dutchies",category="concert",start_date="2026-12-31",time="21:00",
    town="Hermanus",venue="Dutchies Restaurant",venue_address="Grotto Street, Hermanus",
    price_from="",ticket_url="https://www.webtickets.co.za/v2/event.aspx?itemid=1607038629",
    source_url="https://www.webtickets.co.za/v2/event.aspx?itemid=1607038629",source_name="Webtickets")

add(title="Hangklip 10 km (Hangklip Athletics Club)",category="funrun",start_date="2026-12-06",time="07:00",
    town="Pringle Bay",venue="Pringle Bay",venue_address="Pringle Bay",
    price_from="",ticket_url="",source_url="https://runningcalendar.co.za/events/hangklip-10km",
    source_name="RunningCalendar.co.za",
    notes="ASA (BOLA) 10 km road race hosted by Hangklip Athletics Club. Start 07:00. Online entries close 30 Nov 2026, or earlier if the field is full. Temporary ASA licence fee applies if you are not a club member. Exact start-street not shown on the listing.")

add(title="TOP FORM Bay to Bay 2027 (30 km & 15 km)",category="funrun",start_date="2027-01-17",time="05:30",
    town="Cape Town",venue="Glen Country Club",venue_address="Camps Bay, Cape Town",
    price_from="",ticket_url="",source_url="https://runningcalendar.co.za/events/bay-to-bay",
    source_name="RunningCalendar.co.za",
    notes="30 km from 05:30 at Glen Country Club, Camps Bay, and 15 km (walkers welcome) from 07:00 at Mainstream Mall, Hout Bay. Hosted by Top Form Athletics Club (ASA WPA). Online entries are open on RunningCalendar. A limited number of T-shirts are listed at R250 with the entry.")

add(title="Groot Brakrivier Waterfront 5 km Fun Run/Walk",category="funrun",start_date="2026-11-21",end_date="2027-02-27",
    occurrences=["2026-11-21", "2026-11-28", "2026-12-05", "2026-12-12", "2026-12-19", "2026-12-26", "2027-01-02", "2027-01-09", "2027-01-16", "2027-01-23", "2027-01-30", "2027-02-06", "2027-02-13", "2027-02-20", "2027-02-27"],recurrence="Every Saturday, 07:30-09:00",
    time="07:30-09:00",town="Groot Brak",venue="Groot Brakrivier Waterfront",venue_address="1 Station Road, Groot Brak",
    price_from="",ticket_url="",source_url="https://visitmosselbay.co.za/event/groot-brakrivier-waterfront-5km-fun-run-walk/",
    source_name="Visit Mossel Bay (tourism calendar)",
    notes="Weekly 5 km fun run/walk at the Groot Brak waterfront, listed on Visit Mossel Bay for Saturdays from 21 Nov 2026 through 27 Feb 2027.")


# ---------------- Race refresh 19 Nov 2026 ----------------
# Hand-checked on Entry Ninja and Quicket the same day. Nothing invented.

add(title="Eden Triathlon League 2026/27 Event #2 (Super Sprint / Sprint / Standard)",category="funrun",
    start_date="2026-12-06",time="07:00",town="Groot Brak",venue="Groot Brak River Waterfront",
    venue_address="1 Station Road, Great Brak River",price_from="R60",alt_sources=["https://visitmosselbay.co.za/event/eden-triathlon/"],
    ticket_url="https://www.entryninja.com/events/84768",
    source_url="https://www.entryninja.com/events/84768",source_name="Entry Ninja",
    notes="Eden Triathlon Federation league event. Super Sprint (400 m swim, 10 km cycle, 2.5 km run), Sprint (750 m, 20 km, 5 km) and Standard (1.5 km, 40 km, 10 km), plus AquaBike and team options. Start 07:00. Visit Mossel Bay (Nov 2026): the event has moved to the Groot Brak River Waterfront.",
    lat=-34.054045842536,lng=22.219423958722,geo_source="event page")

add(title="7Passes MTB 2027 (76 km & 38 km)",category="funrun",start_date="2027-01-03",time="07:30",
    town="Knysna",venue="The Farm Knysna",venue_address="Old Cape Rd, Simola Hill, Knysna, 6571",price_from="R300",
    ticket_url="https://www.entryninja.com/events/84492",
    source_url="https://www.entryninja.com/events/84492",source_name="Entry Ninja",
    notes="Mountain-bike race at The Farm, Simola Hill. 76 km and 38 km (including e-bike classes). Entry Ninja lists the event from 07:30.",
    lat=-34.017117485357,lng=23.028752942657,geo_source="event page")

add(title="Attakwas Half & Mini (47 km & 32.3 km MTB)",category="funrun",start_date="2027-01-16",time="10:30",
    town="Groot Brak",venue="Pine Creek Caravan Park",venue_address="Pine Creek Caravan Park, Groot Brakrivier",price_from="R300",
    ticket_url="https://www.entryninja.com/events/83580",
    source_url="https://www.entryninja.com/events/83580",source_name="Entry Ninja",
    alt_sources=["https://www.entryninja.com/events/83581","http://atta.co.za"],
    notes="Shorter Attakwas mountain-bike options, starting at 10:30 at Pine Creek, Groot Brak: Half 47 km (1,100 m climbing) and Mini 32.3 km (550 m climbing). The 121 km Extreme starts earlier the same day in Oudtshoorn.",
    lat=-34.0403719,lng=22.219897,geo_source="event page")

add(title="Leopard Crawl MTB and Trail 2027 (60 / 45 / 18 km MTB & 13 km trail)",category="funrun",
    start_date="2027-02-20",time="06:45",town="Oudtshoorn",venue="Wesbank Primary School",
    venue_address="Wesbank Primary School, Vrede Street, Oudtshoorn",price_from="R120",
    ticket_url="https://www.entryninja.com/events/84817",
    source_url="https://www.entryninja.com/events/84817",source_name="Entry Ninja",
    notes="MTB and trail event at Wesbank Primary School. Entry Ninja lists the day from 06:45, with 60 km, 45 km and 18 km rides and a 13 km trail run.",
    lat=-33.5975215,lng=22.1927687,geo_source="event page")

add(title="Tsitsikamma 4-Day MTB (24–28 Feb 2027, 200 km)",category="funrun",
    start_date="2027-02-24",end_date="2027-02-28",time="12:00 on 24 Feb",town="The Crags",
    venue="Firefly Falls",venue_address="Kurland Loredo South Road, The Crags, Plettenberg Bay, 6602",price_from="",
    ticket_url="https://www.entryninja.com/events/82486",
    source_url="https://www.entryninja.com/events/82486",source_name="Entry Ninja",
    notes="Four-day mountain-bike tour of about 200 km, starting at Firefly Falls in The Crags. Entry Ninja lists the event from 12:00 on 24 Feb to the end of 27 Feb (shown as 28 Feb 00:00).",
    lat=-33.9472294,lng=23.5044094,geo_source="event page")

add(title="TITAN Trail Run at Benguela Cove (10 km & 5 km)",category="funrun",
    start_date="2026-12-06",time="07:30 (5 km 07:45)",town="Hermanus",
    venue="Benguela Cove Lagoon Wine Estate",venue_address="R43, Botriver Lagoon, Walker Bay, Hermanus, 7200",price_from="R230",
    ticket_url="https://www.entryninja.com/events/83448",
    source_url="https://www.entryninja.com/events/83448",source_name="Entry Ninja",
    notes="5 km and 10 km trail run at Benguela Cove. 10 km at 07:30, 5 km at 07:45.",
    lat=-34.3458633,lng=19.1347293,geo_source="event page")

add(title="The Stanford 100 Miler (100 / 50 / 25 mile gravel)",category="funrun",
    start_date="2026-12-05",time="07:30",town="Stanford",venue="Stanford Hills Estate",
    venue_address="Stanford Hills Estate, Stanford",price_from="R400",
    ticket_url="https://www.entryninja.com/events/83965",
    source_url="https://www.entryninja.com/events/83965",source_name="Entry Ninja",
    alt_sources=["https://thestanford100miler.co.za/"],
    notes="Gravel race in the Stanford Valley: 100 miles (169 km) from 07:30, 50 miles (77 km) and 25 miles (40 km). E-bike classes on the 50 and 25 mile routes.",
    lat=-34.4226932,lng=19.4738643,geo_source="event page")

add(title="Grootvadersbosch Trail Run (30 km & 14 km)",category="funrun",
    start_date="2027-02-13",time="06:30",town="Heidelberg",venue="Grootvadersbosch Nature Reserve",
    venue_address="Grootvadersbosch Nature Reserve",price_from="R790",
    ticket_url="https://www.entryninja.com/events/84584",
    source_url="https://www.entryninja.com/events/84584",source_name="Entry Ninja",
    notes="Trail run at Grootvadersbosch Nature Reserve, near Heidelberg. Entry Ninja lists the day from 06:30, with about 30 km and 14 km options.",
    lat=-33.985568809688,lng=20.823333402252,geo_source="event page")

_sfs=["2026-12-16","2026-12-18","2026-12-19","2026-12-21","2026-12-22","2026-12-23","2026-12-27","2026-12-29","2026-12-30","2026-12-31"]
add(title="St Francis Sport Summer Series 2026",category="funrun",start_date=_sfs[0],end_date=_sfs[-1],
    occurrences=_sfs,recurrence="Ten events, 16–31 Dec 2026",time="08:00 on 16 Dec",
    town="St Francis Bay",venue="Venues around St Francis Bay",venue_address="St Francis Bay",price_from="R20",
    ticket_url="https://www.entryninja.com/events/84769",
    source_url="https://www.entryninja.com/events/84769",source_name="Entry Ninja",
    alt_sources=["http://www.stfrancissport.co.za"],
    notes="Summer series in St Francis Bay, listed on Entry Ninja: 16 Dec Paradise Beach road run/walk 10/5/1 km from 08:00; 18 Dec Cape St Francis Resort 10 km and 5 km; 19 Dec pet-friendly beach walk/run 5 km; 21 Dec Seal Point Estates trail 21 km; 22 Dec River Club canal swim; 23 Dec swim-and-run duathlon; 27 Dec Harbour2Harbour swim 2.3 km; 29 Dec quadrathlon; 30 Dec Sand River trail 14 km and 5 km; 31 Dec MTB/e-bike 30/15/5 km.",
    lat=-34.1612018,lng=24.8191001,geo_source="event page")

add(title="Timbercity Red Hill Marathon & Classic 2027 (42.2 / 36 / 13 km)",category="funrun",
    start_date="2027-01-30",time="05:00 (13 km 06:00)",town="Cape Town",venue="Fish Hoek Sports Ground",
    venue_address="Nelson Rd, Fish Hoek, Cape Town, 7974",price_from="R71",
    ticket_url="https://www.entryninja.com/events/84761",
    source_url="https://www.entryninja.com/events/84761",source_name="Entry Ninja",
    notes="42.2 km marathon and 36 km classic from 05:00, and a 13 km challenge from 06:00, starting at Fish Hoek Sports Ground. Entry Ninja also lists the event day from 06:00.",
    lat=-34.1274766,lng=18.4080847,geo_source="event page")

add(title="View Church Fun Run (10 km & 5 km)",category="funrun",start_date="2027-01-30",time="08:00 (5 km 08:15)",
    town="Cape Town",venue="Tygerberg High School",venue_address="5 Fairfield St, De Tijger, Cape Town, 7500",price_from="R150",
    ticket_url="https://www.entryninja.com/events/84524",
    source_url="https://www.entryninja.com/events/84524",source_name="Entry Ninja",
    notes="10 km from 08:00 and 5 km from 08:15 at Tygerberg High School, in support of the Ravensmead Learning Centre.",
    lat=-33.8932999,lng=18.5944499,geo_source="event page")

add(title="RCS Gugs Race Run for Unity (10 km & 4.5 km fun run)",category="funrun",
    start_date="2026-12-16",time="06:30 (fun run 06:45)",town="Cape Town",venue="NY 49 Stadium, Gugulethu",
    venue_address="Gugulethu, Cape Town, 7750",price_from="R40",
    ticket_url="https://www.entryninja.com/events/84709",
    source_url="https://www.entryninja.com/events/84709",source_name="Entry Ninja",
    notes="10 km road race from 06:30 and 4.5 km fun run from 06:45 at NY 49 Stadium, Gugulethu. Entry Ninja lists free entry for ages 70+.",
    lat=-33.9888311,lng=18.5678461,geo_source="event page")

add(title="Aspen 10 km & 5 km",category="funrun",start_date="2026-11-28",time="06:00 (5 km 06:15)",
    town="Gqeberha",venue="Protea Child Care Centre",
    venue_address="Blackthorn Avenue, Forest Hill Drive, Gqeberha",price_from="R65",
    ticket_url="https://www.entryninja.com/events/84491",
    source_url="https://www.entryninja.com/events/84491",source_name="Entry Ninja",
    alt_sources=["https://www.facebook.com/AspenAC/"],
    notes="Aspen Athletics Club 10 km from 06:00 and 5 km from 06:15, hosted under EPA and ASA rules.",
    lat=-33.985171,lng=25.634392,geo_source="event page")

add(title="Pebbles Project Open Day Fun Run/Walk (4.5 km)",category="funrun",
    start_date="2026-11-20",time="08:30",town="Stellenbosch",venue="Villiera Wine Farm / Pebbles Project",
    venue_address="R101, Koelenhof, Stellenbosch",price_from="",
    ticket_url="https://www.quicket.co.za/events/402233-open-day-fun-runwalk/#tickets",
    source_url="https://www.quicket.co.za/events/402233-open-day-fun-runwalk/",source_name="Quicket",
    notes="4.5 km run/walk at Villiera Wine Farm for the Pebbles Project Open Day, 08:30–10:00, open to runners, walkers and families.",
    lat=-33.83628,lng=18.7913647,geo_source="event page")

add(title="Sandy Bay Family Fun Run",category="funrun",start_date="2026-11-28",time="08:00",
    town="Cape Town",venue="Sandy Bay parking area",venue_address="Sandy Bay, Hout Bay, Cape Town",price_from="",
    ticket_url="https://www.quicket.co.za/events/403554-sandy-bay-family-fun-run/#tickets",
    source_url="https://www.quicket.co.za/events/403554-sandy-bay-family-fun-run/",source_name="Quicket",
    notes="Family fun day and fun run at the Sandy Bay parking area, from 08:00. Quicket does not list a race distance.",
    lat=-34.0233345,lng=18.3308334,geo_source="event page")

add(title="Majik Forest Bloom & Move Run/Walk (5 km)",category="funrun",start_date="2026-11-29",time="07:00",
    town="Cape Town",venue="Majik Forest Shopping Centre",
    venue_address="Koelenhof Street, Van Riebeeckshof, Cape Town",price_from="R100",
    ticket_url="https://www.quicket.co.za/events/390726-majik-forest-bloom-move-runwalk/#tickets",
    source_url="https://www.quicket.co.za/events/390726-majik-forest-bloom-move-runwalk/",source_name="Quicket",
    notes="5 km family run/walk at Majik Forest Shopping Centre, from 07:00. Entry R100 on Quicket.",
    lat=-33.8585625,lng=18.6127758,geo_source="event page")

# ---- Cape Town / Winelands races from new weekly-checkable sources (20 Nov 2026) ----
# Weekly-check: Western Province Athletics events calendar (https://wpa.org.za/events/ and
# /wp-json/tribe/events/v1/events), Top Events (https://topevents.co.za/events/ and
# /calendar/), and The Trail Series by Wildrunner (https://www.trailseries.co.za/races).
_WPA_FIX="https://wpa.org.za/wp-content/uploads/2026/01/WPA-Fixtures-List-2026_Draft-V3.pdf"
_WPA="Western Province Athletics (events calendar)"
_TE="Top Events"

add(title="MPTitans Road Race (21 km & 10 km)",category="funrun",start_date="2026-11-21",time="",
    town="Cape Town",venue="Rocklands Sports Field",venue_address="Rocklands, Mitchells Plain, Cape Town",
    price_from="",ticket_url="",
    source_url="https://wpa.org.za/event/mptitans-road-race-3/",source_name=_WPA,
    alt_sources=[_WPA_FIX],
    notes="WPA lists this road race on 21 November 2026. The official 2026 fixtures list gives 21 km and 10 km at Rocklands Sports Field, hosted by MPTitans. No start time or entry fee is published on the event page.")

add(title="Phoenix Emancipation of Enslaved People 10 km",category="funrun",start_date="2026-11-22",time="",
    town="Cape Town",venue="Castle of Good Hope",venue_address="Castle of Good Hope, Cape Town",
    price_from="",ticket_url="",
    source_url="https://wpa.org.za/event/phoenix-emancipation-of-enslaved-people-10km-3/",source_name=_WPA,
    alt_sources=[_WPA_FIX],
    notes="WPA lists this 10 km road race on 22 November 2026. The official 2026 fixtures list places it at the Castle of Good Hope, hosted by Phoenix AC. No start time or entry fee is published on the event page.")

add(title="Metropolitan 10 km",category="funrun",start_date="2026-11-25",time="",
    town="Cape Town",venue="",venue_address="",price_from="",ticket_url="",
    source_url="https://wpa.org.za/event/metropolitan-10km-4/",source_name=_WPA,
    alt_sources=[_WPA_FIX],
    notes="WPA lists this 10 km road race on 25 November 2026, hosted by Metropolitan AC. The event page and fixtures list do not publish a venue, start time or entry fee.")

add(title="Take a Step Against Gender Based Violence 5 km",category="funrun",
    start_date="2026-11-29",time="08:00",town="Cape Town",venue="Ratanga Park, Century City",
    venue_address="Ratanga Park, Century City, Cape Town",price_from="R100",
    ticket_url="https://gbv.topevents.co.za/",
    source_url="https://topevents.co.za/event/take-a-step-against-gender-based-violence-5km-2026/",source_name=_TE,
    notes="Smile FM 5 km run/walk at Ratanga Park, Century City, from 08:00 (event listed until 11:00). Adults R100, children under 12 R50; entries close 26 November 2026. All entry fees go to the Saartjie Baartman Centre.")

add(title="AVBOB 15 km",category="funrun",start_date="2026-11-29",time="",
    town="Cape Town",venue="Pick n Pay Centre, Table View",
    venue_address="Table View, Cape Town",price_from="",ticket_url="",
    source_url="https://wpa.org.za/event/avbob-15-km-4/",source_name=_WPA,
    alt_sources=[_WPA_FIX,"https://runningcalendar.co.za/events/tygerberg-ac-15-km"],
    notes="WPA lists this 15 km road race on 29 November 2026. The official 2026 fixtures list places it at the Pick n Pay Centre, Table View, hosted by Tygerberg. No start time or entry fee is published on the event page. Note: RunningCalendar (checked 23 Nov 2026) lists this race as the Tygerberg AVBOB 15km on Saturday 28 November 2026 at 06:00 from Tableview Shopping Centre (R140), while WPA lists Sunday 29 November. Check with Tygerberg AC before race day.")

add(title="Robben Island Memorial Run (10 km)",category="funrun",
    start_date="2026-12-05",end_date="2026-12-06",time="",
    town="Cape Town",venue="Robben Island",venue_address="Robben Island, Cape Town",
    price_from="",ticket_url="",
    source_url="https://wpa.org.za/event/robben-island-memorial-run-3/",source_name=_WPA,
    alt_sources=["https://wpa.org.za/event/robben-island-memorial-run-4/",_WPA_FIX],
    notes="WPA lists the Robben Island Memorial Run as a 10 km public event on both 5 and 6 December 2026. No start time or entry fee is published on the event pages.")

add(title="Growthpoint Properties Sundowner 10 km & 5 km Fun Run",category="funrun",
    start_date="2026-12-08",time="18:00 (5 km 18:15)",town="Cape Town",
    venue="Green Point Cricket Club",venue_address="Vlei Road, Green Point, Cape Town",price_from="R70",
    ticket_url="https://gpps.topevents.co.za/",
    source_url="https://topevents.co.za/event/growthpoint-properties-sundowner-10km-run-walk-and-5km-fun-run-2026/",
    source_name=_TE,alt_sources=["https://wpa.org.za/event/growthpoint-properties-sundowner-10km-4/"],
    notes="10 km run/walk from 18:00 and 5 km fun run from 18:15, starting on Vlei Road, Green Point, and finishing at Green Point Cricket Club. 5 km R70; 10 km licensed seniors R140, unlicensed R200. The 10 km is online pre-entry only and chip-timed. Hosted under ASA and WPA rules.")

add(title="Taalmonument Night Race (10 km & 5 km)",category="funrun",
    start_date="2026-12-09",time="18:00 (5 km 18:15)",town="Paarl",
    venue="Taalmonument, Paarl",venue_address="Taalmonument, Paarl",price_from="R60",
    ticket_url="https://taalmonument.topevents.co.za/",
    source_url="https://topevents.co.za/event/taalmonument-night-race-2026/",source_name=_TE,
    notes="Paarl Athletics Club night race at the Taalmonument: 10 km run/walk at 18:00 and 5 km fun run at 18:15, with a 20:00 cutoff. 5 km R60; 10 km licensed seniors R150, unlicensed R230. No race-day entries. Entries close 6 December 2026.")

add(title="Bottelary 10 km & 5 km",category="funrun",start_date="2026-12-13",time="06:30",
    town="Cape Town",venue="Sarepta High School, Kuils River",
    venue_address="Sarepta High School, Kuilsriver",price_from="",ticket_url="",
    source_url="https://wpa.org.za/event/bottelary-10km/",source_name=_WPA,
    alt_sources=[_WPA_FIX],
    notes="WPA lists this road race on 13 December 2026 from 06:30 to 17:00 at Sarepta High School, Kuils River, organised by Bottelary AC. The official fixtures list gives 10 km and 5 km. No entry fee is published on the event page.")

add(title="30th Tokai Manor House Run (16 km & 8 km)",category="funrun",
    start_date="2026-12-26",time="06:30 (8 km 06:45)",town="Cape Town",
    venue="Cape Academy of Maths, Constantia",
    venue_address="Corner of Firgrove and Spaanschemat Road, Constantia, Cape Town",price_from="R120",
    ticket_url="https://manorhouse.topevents.co.za/",
    source_url="https://topevents.co.za/event/30th-tokai-manor-house-run-2026/",source_name=_TE,
    notes="Southern Striders race at the Cape Academy of Maths, Constantia: 16 km from 06:30 (licensed R150, unlicensed R235) and 8 km fun run from 06:45 (R120). Event listed until 11:00. Entries close 9 December 2026.")

add(title="The Crazy Store Lighthouse Night Race (10 km & 5 km)",category="funrun",
    start_date="2027-02-03",time="18:00 (5 km 18:15)",town="Cape Town",
    venue="Sea Point Promenade",
    venue_address="Beach Road, Sea Point, opposite Winchester Mansions, Cape Town",price_from="R50",
    ticket_url="https://lighthouse.topevents.co.za/",
    source_url="https://topevents.co.za/event/the-crazy-store-lighthouse-night-race-10km-run-walk-and-5km-fun-run-2027-2/",
    source_name=_TE,
    notes="Night race organised by Walmer Athletics Club (as listed on Top Events), on the Sea Point Promenade, start and finish on Beach Road opposite Winchester Mansions. 10 km at 18:00 (licensed seniors R120, unlicensed R190) and 5 km fun run at 18:15 (R50). Event listed until 20:00. Entries close 24 January 2027.")

add(title="Trail Series Super League – Kirstenbosch (15 / 9.5 / 5.2 km)",category="funrun",
    start_date="2027-02-05",time="18:30 (9.5 km 19:00, 5.2 km 19:20)",town="Cape Town",
    venue="Kirstenbosch National Botanical Garden",
    venue_address="Rhodes Drive, Newlands, Cape Town",price_from="",ticket_url="",
    source_url="https://www.trailseries.co.za/kirstenbosch-1",source_name="The Trail Series (Wildrunner)",
    alt_sources=["https://www.trailseries.co.za/races"],
    notes="Wildrunner Trail Series Super League sunset trail run at Kirstenbosch: 15 km at 18:30, 9.5 km at 19:00 and 5.2 km at 19:20. The Trail Series page lists registration from 16:00 at the start/finish.")

add(title="27 For Freedom (27 km, 10 km & 5 km)",category="funrun",
    start_date="2027-02-06",time="06:30 (10 km 07:00, 5 km 08:30)",town="Paarl",
    venue="Drakenstein Correctional Centre",
    venue_address="Drakenstein Correctional Centre, Paarl",price_from="R50",
    ticket_url="https://27ff.topevents.co.za/",
    source_url="https://topevents.co.za/event/27-for-freedom-2027-entries-opening-soon/",source_name=_TE,
    notes="Marks the 37th anniversary of Nelson Mandela's release from Victor Verster Prison (now Drakenstein Correctional Centre). 27 km run/walk at 06:30 (licensed R250, unlicensed R350), 10 km at 07:00 (licensed seniors R160) and 5 km at 08:30 (seniors R50, juniors 14 and under R30). Cutoff 10:30. Entries close 27 January 2027.")

# ---------------- Weekly refresh 23 Nov 2026 ----------------
# Hand-checked on the source URL the same day. Nothing invented.
_RVT="https://www.reedvalley.com/ots/order.php?vendor=1"
_RV2=dict(town="Mossel Bay",venue="ReedValley",venue_address="ReedValley Farm, R327, Mossel Bay",category="concert",time="20:00")
add(title="Basket Case – The Ultimate Green Day Experience (Gareth James) at ReedValley",start_date="2026-12-12",price_from="R220",
    ticket_url=_RVT,source_url=MB+"basket-case-the-ultimate-green-day-experience/",source_name="Visit Mossel Bay (tourism calendar)",alt_sources=[_RVT],
    notes="Live Green Day tribute concert. Food and ReedValley wines available.",**_RV2)
add(title="Van der Aven live at ReedValley",start_date="2026-12-11",price_from="",ticket_url=_RVT,source_url=_RVT,
    source_name="ReedValley (online ticket sales)",notes="Listed on ReedValley's own ticket page for Friday 11 December 2026, 20:00.",**_RV2)
add(title="Country Roads – The Morning After Band live at ReedValley",start_date="2026-12-18",price_from="R250",
    ticket_url=_RVT,source_url=MB+"country-roads-the-morning-after-band-live/",source_name="Visit Mossel Bay (tourism calendar)",alt_sources=[_RVT],
    notes="Evening of country ballads and classic country hits with The Morning After Band. Food, ReedValley wines and a cash bar.",**_RV2)
add(title="Radio Kalahari Orkes at ReedValley",start_date="2026-12-27",price_from="R250",
    ticket_url=_RVT,source_url=MB+"radio-kalahari-orkes/",source_name="Visit Mossel Bay (tourism calendar)",alt_sources=[_RVT],
    notes="Afrikaans party band Radio Kalahari Orkes live at ReedValley.",**_RV2)
add(title="Jan Blohm at ReedValley",start_date="2026-12-29",price_from="R280",
    ticket_url=_RVT,source_url=MB+"jan-blohm-reedvalley/",source_name="Visit Mossel Bay (tourism calendar)",alt_sources=[_RVT],
    notes="Afrikaans rock singer-songwriter Jan Blohm live at ReedValley.",**_RV2)
add(title="Prime Circle – Rock Show at ReedValley",start_date="2027-01-03",price_from="R300",
    ticket_url=_RVT,source_url=MB+"prime-circle-reedvalley/",source_name="Visit Mossel Bay (tourism calendar)",alt_sources=[_RVT],
    notes="South African rock band Prime Circle live at ReedValley.",**_RV2)
add(title="Tina's Turn – Tina Turner Tribute Show at ReedValley",start_date="2027-02-12",price_from="",ticket_url=_RVT,source_url=_RVT,
    source_name="ReedValley (online ticket sales)",notes="Listed on ReedValley's own ticket page as 'TINAS TURN - Tina Turner Tribute Show | Rock Music', Friday 12 February 2027, 20:00.",**_RV2)
add(title="Chester's Got Talent live at ReedValley",start_date="2027-02-26",price_from="",ticket_url=_RVT,source_url=_RVT,
    source_name="ReedValley (online ticket sales)",notes="Listed on ReedValley's own ticket page for Friday 26 February 2027, 20:00. No other details published yet.",**_RV2)

add(title="Festive Carols – Jovann Rocher",category="concert",start_date="2026-12-18",time="18:30-20:30",town="Mossel Bay",
    venue="Dutch Reformed Church Mossel Bay",venue_address="Corner of Church Street and George Road, Mossel Bay",price_from="Free entry",
    source_url=MB+"festive-carols/",source_name="Visit Mossel Bay (tourism calendar)",
    notes="Christmas music evening by young multi-instrumentalist Jovann Rocher (piano, cello, viola, violin, guitar, glockenspiel and recorders). Free entry; contributions to his music fund welcome at the door.")
add(title="Come and Meet Santa! (Betty's Boutique Hotel)",category="community",start_date="2026-12-13",time="11:00-15:00",town="Mossel Bay",
    venue="Betty's Boutique Hotel",price_from="",source_url=MB+"come-and-meet-santa/",source_name="Visit Mossel Bay (tourism calendar)",
    notes="Family day to meet Santa. Spaces are limited; book a meet-and-greet slot in advance.")
add(title="Paint a Penguin – SAPREC Christmas Craft Event",category="community",start_date="2026-12-16",time="11:00-14:00",town="Mossel Bay",
    venue="Point Padel",venue_address="8 Point Road, Mossel Bay",price_from="R100",source_url=MB+"paint-a-penguin-saprec-christmas-craft-event/",
    source_name="Visit Mossel Bay (tourism calendar)",
    notes="Paint your own ceramic penguin (R100 includes penguin, paint, brush and bag) in aid of SAPREC, the Seabirds and Penguin Rehabilitation Centre. Food, drinks and spot prizes. No booking needed.")
add(title="Mooi Uitsig Sunset Run",category="funrun",start_date="2026-12-26",time="16:00",town="Klein Brak",
    venue="Brinkleys River Village",venue_address="Little Brak River",price_from="",ticket_url="https://aswd.co.za/etn/mooiuitsig-sunset-run/",
    source_url=MB+"mooi-uitsig-sunset-run/",source_name="Visit Mossel Bay (tourism calendar)",alt_sources=["https://aswd.co.za/etn/mooiuitsig-sunset-run/"],
    notes="Boxing Day sunset road race at Brinkleys River Village, Little Brak River (listed 16:00-20:00), entries via Athletics SWD. Licensed athletes who forget their IPICO chip pay R20 to borrow one. Distances and fees are on the ASWD entry page.")
add(title="En Fanfare – film screening at the Monroe Theatre",category="film",start_date="2026-11-24",time="18:00-20:30",town="Mossel Bay",
    venue="Monroe Theatre (De Ja Vu Vintage House)",venue_address="Marsh Street, Mossel Bay",price_from="R150",
    source_url=MB+"en-fanfare-at-monroe-theatre/",source_name="Visit Mossel Bay (tourism calendar)",alt_sources=["https://www.facebook.com/DeJaVuVintageHouse"],
    notes="Screening of the French comedy-drama En Fanfare, with something to eat from the kitchen (R150 per person). Limited seats; reserve in advance.")

add(title="Kersliedere by Kerslig (ATKV Hartenbos)",category="concert",start_date="2026-12-24",time="",town="Hartenbos",
    venue="ATKV Amfiteater, Hartenbos",venue_address="ATKV-Hartenbos, Hartenbos",price_from="",
    source_url="https://www.hartenboshuiseienaars.co.za/wp-content/uploads/2026/09/HVHV_Nuusbrief_September_2026_03092026-1.pdf",
    source_name="Hartenbos Vakansiedorp Huiseienaars Vereniging (September 2026 newsletter)",
    alt_sources=["https://hartenbos.co.za/media/hsimv1qy/atkv-hartenbos-vermaakprogram-desember.pdf"],
    notes="Christmas carols by candlelight in the ATKV amphitheatre on 24 December 2026, in aid of Hartenbos Bejaardesorg, as listed in the ATKV amphitheatre programme in the Hartenbos home-owners' September 2026 newsletter. No 2026 time published yet (in 2025 entry was free, gates opened 18:00 and the programme started 20:00).")
add(title="Knysna Sedgefield Hospice Carols by Candlelight",category="concert",start_date="2026-12-16",time="18:30",town="Knysna",
    venue="Kingsway Park, Leisure Island",venue_address="Kingsway Park, Leisure Island, Knysna",price_from="",
    source_url="https://www.hospiceknysna.org.za/news-and-events/up-and-coming-events/",source_name="Hospice Knysna Sedgefield (events page)",
    notes="Hospice's annual carols by candlelight on Leisure Island, Wednesday 16 December 2026 at 18:30.")
_KDD="https://www.n2rs.com/knysna/knysna-diary-december.html"
add(title="Christmas Tree Lighting at Barrington's (in aid of Hospice Plett)",category="community",start_date="2026-12-17",time="",town="Plettenberg Bay",
    venue="Barrington's",venue_address="",price_from="",source_url=_KDD,source_name="Knysna Diary (n2rs.com)",
    notes="Family evening with live music and jazzy Christmas songs, ending at sunset with the lighting of Barrington's coral tree in memory of loved ones. In aid of Hospice Plett.")
add(title="Friends of the Library Christmas Fair",category="market",start_date="2026-12-11",time="09:00-13:00",town="Knysna",
    venue="Cearn Hall, Leisure Isle",venue_address="Cearn Hall, Leisure Isle, Knysna",price_from="",source_url=_KDD,source_name="Knysna Diary (n2rs.com)",
    notes="Handmade crafts, unique gifts and local talent, in support of the local library.")
add(title="The Market @ Transnet Transport Museum (7th edition)",category="market",start_date="2026-12-11",end_date="2027-01-02",time="08:00-20:00",town="George",
    venue="Outeniqua Transport Museum",venue_address="",price_from="",source_url=_KDD,source_name="Knysna Diary (n2rs.com)",
    notes="Holiday market with 100+ stalls, food court, wine and craft beer, live music and big-screen entertainment, and kids' entertainment, at the heritage railway museum.")
add(title="5 Crossings Paddle (Knysna River)",category="sport",start_date="2026-11-29",time="",town="Knysna",
    venue="Old Drift to Knysna Yacht Club",price_from="",source_url="https://www.n2rs.com/knysna/knysna-diary-november.html",source_name="Knysna Diary (n2rs.com)",
    notes="Social paddle down the Knysna River via the five crossings (Old Drift, Red Bridge, The Buttresses, White Bridge, Donkey Bridge), with a bring-and-braai afterwards.")
add(title="Robberg Fine Foods Classic Beach Regatta",category="sport",start_date="2026-12-17",end_date="2026-12-19",time="",town="Plettenberg Bay",
    venue="Hobie Beach",venue_address="Hobie Beach, Plettenberg Bay",price_from="",source_url=_KDD,source_name="Knysna Diary (n2rs.com)",
    notes="Three days of beach-catamaran racing (Hobies, Darts, Nacras and other beach cats) on the bay; good spectating from Hobie Beach.")
add(title="Botanique: Beach Edition at Pili Pili Sedgefield",category="concert",start_date="2026-12-12",time="12:00-22:00",town="Sedgefield",
    venue="Pili Pili Beach Restaurant",venue_address="2 Claude Urban Drive, Myoli Beach, Sedgefield",price_from="R250",
    ticket_url="https://www.howler.co.za/BOTANIQUE14",source_url="https://www.howler.co.za/BOTANIQUE14",source_name="Howler",
    notes="Day-to-evening beach edition of Botanique (ONETWO Sound Solutions and The Node Events): deep funk and organic house, food from Pili Pili. Line-up to be announced. R250 online or at the door.",lat=-34.034889,lng=22.80686,geo_source="nominatim")
add(title="Wildfarm New Years Festival",category="festival",start_date="2026-12-31",end_date="2027-01-02",time="Gate opens 12:00 on 31 Dec",town="Wilderness",
    venue="Wildfarm Homestead",venue_address="291 Whites Road, Wilderness",price_from="R950",
    ticket_url="https://wildfarmbackpackers.com/new-years-festival/",source_url="https://wildfarmbackpackers.com/new-years-festival/",source_name="Wildfarm Backpackers (official site)",
    notes="Three nights of music on the farm (31 Dec, 1 and 2 Jan), one pass for all three. Early-bird R950 until 30 November, then R1 350. Line-up to be announced. Book via WhatsApp 067 416 6773; rooms and camping booked separately.")
add(title="Christmas Day Lunch at Earth & Fire (Blackwaters River Lodge)",category="festive",start_date="2026-12-25",time="",town="Knysna",
    venue="Earth & Fire Restaurant, Blackwaters River Lodge",venue_address="N2 between Knysna and Sedgefield, opposite the Buffalo Bay turn-off",price_from="R495",
    source_url="https://www.restaurants10.org/ZA/Knysna/1422419188041966/Earth-%26-Fire-Restaurant-at-Blackwaters",source_name="Earth & Fire at Blackwaters (Facebook posts, via restaurants10.org)",
    notes="Annual Christmas lunch, two options: sit-down Christmas Feast R895 pp (kids 6-12 R450, vegan R795) or a Christmas Picnic on the river banks R495 pp (kids R250, vegan R450). Open to non-residents. Book by DM or 065 517 8923. Post dated 26 Oct 2026.",lat=-34.02977,lng=22.93848,geo_source="event page")
_RB="https://www.redberryfarm.co.za/whats-on/"
add(title="Redberry Farm Trail Run – Run It Back (5 km & 9 km)",category="funrun",start_date="2026-11-28",time="08:00 (registration from 07:15)",town="George",
    venue="Redberry Farm",venue_address="Redberry Farm, Blanco, George",price_from="R30",source_url=_RB,source_name="Redberry Farm (What's On)",
    notes="Untimed 5 km (R30) or 9 km (R50) trail run through the strawberry and kiwi fields; entry on the day. Proceeds to Empower. No dogs.")
add(title="Redberry Farm Trail Run – NSRI (5 km & 9 km)",category="funrun",start_date="2026-12-19",time="08:00 (entry from 07:15)",town="George",
    venue="Redberry Farm",venue_address="Redberry Farm, Blanco, George",price_from="R30",source_url=_RB,source_name="Redberry Farm (What's On)",
    notes="Untimed 5 km (R30) or 9 km (R50) trail run through the strawberry and kiwi fields with Outeniqua views; entry on the day. Proceeds to the NSRI.")
add(title="Môreson Mile Open Water Swim 2027",category="sport",start_date="2027-02-20",time="08:30",town="Wilderness",
    venue="Island Lake Resort",venue_address="Island Lake, Wilderness",price_from="",source_url="https://www.georgeherald.com/Whatson",source_name="George Herald (What's On)",
    notes="Sixth Môreson Mile at Island Lake: 350 m, 800 m, 1.6 km and 3 km open-water swims. Early-bird entries until 15 January 2027. Proceeds go to the Môreson Child & Youth Care Centre in George.")
add(title="The Parlotones live in George",category="concert",start_date="2026-12-21",time="19:30",town="George",venue="",price_from="R250",
    ticket_url="https://www.webtickets.co.za/v2/event.aspx?itemid=1607339456",source_url="https://www.webtickets.co.za/v2/event.aspx?itemid=1607339456",source_name="Webtickets",
    notes="Part of The Parlotones' December summer shows. The Webtickets page does not name the George venue yet. Tickets R250-R350.")

# Cape Town & coast races (RunningCalendar, 23 Nov 2026)
_RC="https://runningcalendar.co.za/events/"
add(title="Nedbank SportSA Run Century City (10 km)",category="funrun",start_date="2026-12-12",time="15:00",town="Cape Town",
    venue="Ratanga Park, Century City",venue_address="Ratanga Park, Century City, Cape Town",price_from="R250",ticket_url="https://www.entryninja.com/events/84227",
    source_url=_RC+"sportsa-run-century-city",source_name="RunningCalendar.co.za",alt_sources=["https://wpa.org.za/event/sport-sa-century-city-3/"],
    notes="10 km road race from 15:00 at Ratanga Park. RunningCalendar shows entries sold out.")
add(title="FinGlobal Onrus 10 km & 6 km Fun Run",category="funrun",start_date="2026-12-19",time="07:00",town="Hermanus",
    venue="Onrus Beach (Milk on the Beach)",venue_address="Onrus Beach, Onrus",price_from="R160",ticket_url="https://entrytickets.net/onrus10k",
    source_url=_RC+"onrus-10km",source_name="RunningCalendar.co.za",lat=-34.418513,lng=19.178267,geo_source="event page",
    notes="Whalers Athletics Club race at Onrus Beach: 10 km and 6 km from 07:00. Online entries open until 15 December.")
add(title="Runners Memorial Race (8 km)",category="funrun",start_date="2026-12-31",time="06:30",town="Cape Town",
    venue="Mouille Point Lighthouse",venue_address="Mouille Point, Cape Town",price_from="",
    source_url=_RC+"runners-memorial-race",source_name="RunningCalendar.co.za",lat=-33.901453,lng=18.399863,geo_source="event page",
    notes="Edgemead AC's 8 km New Year's Eve morning road race from Mouille Point Lighthouse. Entry fees not published yet.")
add(title="Hohenort 15 km",category="funrun",start_date="2027-01-09",time="06:00",town="Cape Town",
    venue="Alphen Centre, Constantia",venue_address="Constantia Main Road, Constantia, Cape Town",price_from="R140",
    ticket_url="https://www.pinelandsathleticclub.co.za/running/road-racing-events/hohenort-15km/hohenort-15km-enter-online/",
    source_url=_RC+"hohenort-15km",source_name="RunningCalendar.co.za",lat=-34.019631,lng=18.445915,geo_source="event page",
    notes="Pinelands Athletic Club's 15 km road race from the Alphen Centre, Constantia, at 06:00. Online entries open.")
add(title="Nu Generation Homes 10 km (Brackenfell AC)",category="funrun",start_date="2027-01-30",time="07:00",town="Cape Town",
    venue="Meridian Pinehurst, Durbanville",venue_address="6 Campus Way, Pinehurst, Durbanville",price_from="",
    source_url=_RC+"brackenfell-10km",source_name="RunningCalendar.co.za",lat=-33.826522,lng=18.695436,geo_source="event page",
    notes="Brackenfell Athletics Club road race: 10 km and 5 km from 07:00. 2027 fees and entry link not published yet.")
add(title="HOKA Half Runfest Cape Town (21.1 / 10 / 5 km)",category="funrun",start_date="2027-02-13",time="06:00",town="Cape Town",
    venue="Green Point Cricket Club",venue_address="Fritz Sonnenberg Road, Green Point, Cape Town",price_from="",ticket_url="https://www.entryninja.com/events/84275",
    source_url=_RC+"hoka-half-runfest-cape-town",source_name="RunningCalendar.co.za",lat=-33.904422,lng=18.407572,geo_source="event page",
    notes="Half marathon, 10 km and 5 km from 06:00, starting on Fritz Sonnenberg Road and finishing at Green Point Cricket Club. Online entries open (half marathon R469).")
add(title="ABAX Milkwood Run (21.1 / 10 / 5 km)",category="funrun",start_date="2027-02-14",time="06:30",town="Cape Town",
    venue="Soetwater Resort, Kommetjie",venue_address="Soetwater Resort, Kommetjie",price_from="",
    source_url=_RC+"milkwood-run",source_name="RunningCalendar.co.za",lat=-34.173632,lng=18.340946,geo_source="event page",
    notes="Harfield Harriers race at Soetwater, Kommetjie: 21.1 km, 10 km and 5 km from 06:30 (entry from R200 for the longest distance per RunningCalendar).")
add(title="NG Kerk Bloubergstrand Fun Run (8 / 5 / 3 km)",category="funrun",start_date="2027-02-27",time="08:00",town="Cape Town",
    venue="NG Kerk Bloubergstrand",venue_address="3 Batavia Road, Bloubergstrand",price_from="",
    source_url=_RC+"ng-kerk-bloubergstrand-pretstap",source_name="RunningCalendar.co.za",lat=-33.800192,lng=18.459408,geo_source="event page",
    notes="Church fun run (pretstap) with 8 km, 5 km and 3 km options from 08:00.")
add(title="Century City Express with Discovery Vitality (10 km & 5 km)",category="funrun",start_date="2027-02-27",time="07:00",town="Cape Town",
    venue="Central Park, Century City",venue_address="Century Way, Century City, Cape Town",price_from="R145",ticket_url="https://racepass.com/za/races/century-city-express",
    source_url=_RC+"century-city-express",source_name="RunningCalendar.co.za",lat=-33.888392,lng=18.512273,geo_source="event page",
    notes="Century City Athletics Club race from 07:00, starting on Century Way and finishing at Central Park. 10 km and 5 km; online entries open.")
add(title="Asado de Navidad – Christmas Lunch at The BOMA, Hangklip Hotel",category="festive",start_date="2026-12-25",time="12:30",town="Pringle Bay",
    venue="The Hangklip Hotel – The BOMA",price_from="",ticket_url="https://www.quicket.co.za/events/409895-christmas-lunch-boma-asado-de-navidad/",
    source_url="https://www.quicket.co.za/events/409895-christmas-lunch-boma-asado-de-navidad/",source_name="Quicket",
    notes="Christmas Day lunch feast cooked on fire at the Hangklip Hotel's BOMA.")
add(title="Festive Opener (DJ Raywill & DJ Beekay)",category="community",start_date="2026-11-26",time="19:00-23:30",town="Groot Brak",venue="Friemersheim Community Hall",venue_address="Friemersheim, Great Brak River",price_from="",ticket_url="",source_url="https://visitmosselbay.co.za/event/festive-opener/",source_name="Visit Mossel Bay (tourism calendar)",alt_sources=[],notes="Community DJ night by Brothers On Deck Entertainment with DJ Raywill and DJ Beekay.")

# ---------------- Weekly refresh 30 Nov 2026 ----------------
# Hand-checked on the source URL the same day (30 Nov 2026). Nothing invented; conflicts are noted.
_VK="https://www.visitknysna.co.za/whats-on/events/"
_VG="https://visitgeorge.co.za/event/"
_KDD="https://www.n2rs.com/knysna/knysna-diary-december.html"
_EN="https://www.entryninja.com/events/"
# --- Mossel Bay / Hartenbos / Groot Brak (Visit Mossel Bay calendar) ---
add(title="Liggie Fees – Christmas carols & festive lights switch-on (Harry Giddey Park)",category="community",start_date="2026-12-11",time="Stalls from 17:00, festivities from 18:00",
    town="Mossel Bay",venue="Harry Giddey Park",venue_address="Montagu Street, Mossel Bay",price_from="",
    source_url=MB+"liggie-fees-in-harry-giddy-park/",source_name="Visit Mossel Bay (tourism calendar)",
    notes="Mossel Bay's annual Christmas carols evening and switching-on of the municipal festive lights. Food and other stalls from 17:00, festivities from 18:00; bring a blanket and pillows to sit on.")
_occ=["2026-12-04","2026-12-05","2026-12-11","2026-12-12","2026-12-19"]
add(title="Made in The Bay Makers Market (Market Cafe)",category="market",start_date=_occ[0],end_date=_occ[-1],occurrences=_occ,
    recurrence="Fridays 16:00-21:00 and Saturdays 09:00-14:00 (4/5, 11/12 and 19 Dec)",time="",town="Mossel Bay",venue="Market Cafe",venue_address="8 Market Street, Mossel Bay",
    price_from="",source_url=MB+"made-in-the-bay-makers-market/",source_name="Visit Mossel Bay (tourism calendar)",
    notes="100% handmade goods by Mossel Bay makers (no drop-shipping, imports or AI art). Dates and times as listed on the Visit Mossel Bay calendar.")
add(title="Art, Wine & Inspiration in Dana Bay (Lifestyle & Art Gallery exhibition)",category="arts",start_date="2026-12-11",end_date="2026-12-19",time="10:00-16:00",
    town="Mossel Bay",venue="Lifestyle & Art Gallery, Dana Bay",venue_address="Dana Bay, Mossel Bay",price_from="Free entry",
    source_url=MB+"art-wine-inspiration-in-dana-bay/",source_name="Visit Mossel Bay (tourism calendar)",
    notes="Multi-artist exhibition with an art & wine experience, a behind-the-scenes look at some of the Masters, a community art project, a painting to win and Christmas gift shopping. Free entry, registration required. Not listed on 15 Dec.")
add(title="Lights and Lanterns (Long Street, Great Brak River)",category="community",start_date="2026-12-20",time="18:00-21:00",town="Groot Brak",
    venue="Long Street",venue_address="39 Long Street, Great Brak River",price_from="",source_url=MB+"lights-and-lanterns-2/",source_name="Visit Mossel Bay (tourism calendar)",
    notes="An evening of candles, lanterns and community along Long Street. Bring a picnic and a blanket.")
add(title="GB Night Ride (night MTB ride & 5 km walk)",category="funrun",start_date="2026-12-26",time="19:30-21:00",town="Groot Brak",
    venue="Great Brak River",price_from="",source_url=MB+"gb-night-ride/",source_name="Visit Mossel Bay (tourism calendar)",
    notes="New holiday event: a mountain-bike ride under the stars plus a relaxed 5 km stride/walk for all fitness levels.")
# --- George / Wilderness / Victoria Bay ---
add(title="Fill Up Thembalethu – 2nd Annual George Musical Festival",category="festival",start_date="2026-12-06",time="10:00-23:00",town="George",
    venue="Thembalethu Stadium",venue_address="Thembalethu, George",price_from="R150",
    ticket_url="https://computicket.com/event/2nd-annual-george-musical-festival-fill-up-thembalethu/d8a4f500-68ce-4dcd-80fa-c0d78e2cbba4",
    source_url="https://computicket.com/event/2nd-annual-george-musical-festival-fill-up-thembalethu/d8a4f500-68ce-4dcd-80fa-c0d78e2cbba4",source_name="Computicket",
    alt_sources=["https://www.toodoo.co.za/2nd-annual-george-musical-festival-fill-up-thembalethu/",_VG+"gmf-presents-fill-up-thembalethu-stadium-2nd-annual-edition/",_KDD],
    notes="Day-long live music festival with leading South African artists. No under-18s. Computicket and toodoo list Sunday 6 December 2026 (10:00-23:00); Visit George and the Knysna Diary list 12 December, so check before you go.")
add(title="SCAVA – The Art of Christmas (art & makers' market)",category="market",start_date="2026-12-12",end_date="2026-12-16",time="",town="George",
    venue="George Museum",venue_address="Courtenay Street, George",price_from="",source_url=_VG+"scava-the-art-of-christmas/",source_name="Visit George (official tourism site)",
    notes="Festive art and makers' market by the South Cape Association for Visual Arts (SCAVA), part of the George Festival: original art, handcrafted products and gifts.")
add(title="Long Table – an ultimate cultural experience (George Festival)",category="arts",start_date="2026-12-15",time="09:00-15:00",town="George",
    venue="George Museum",venue_address="Courtenay Street, George",price_from="",source_url=_VG+"long-table-an-ultimate-cultural-experience/",source_name="Visit George (official tourism site)",
    notes="Cultural gathering hosted by George Library at the George Museum as part of the George Arts & Sports Festival: local stories, heritage, live music and spoken word, with light refreshments.")
add(title="Kiddies Fun Zone (George Festival)",category="community",start_date="2026-12-15",time="09:00-15:00",town="George",
    venue="George Library",venue_address="George",price_from="",source_url=_VG+"kiddies-fun-zone/",source_name="Visit George (official tourism site)",
    notes="Activities, games and entertainment for children during the George Festival.")
add(title="Home of Golf Sundowner Challenge (George Festival)",category="sport",start_date="2026-12-13",end_date="2026-12-15",time="",town="George",
    venue="Kingswood Golf Estate, George Golf Club and Oubaai Golf Estate",price_from="",source_url=_VG+"home-of-golf-sundowner-challenge/",source_name="Visit George (official tourism site)",
    notes="Three-day fourball golf challenge at three George courses, hosted by Home of Golf Africa as part of the George Festival. Book online.")
add(title="Eden Disc Golf Championship (1st)",category="sport",start_date="2026-12-06",time="",town="George",venue="Rooirivierrif Golf Club",price_from="",
    source_url=_KDD,source_name="Knysna Diary (n2rs.com)",
    notes="PDGA-sanctioned 2 x 18-hole rounds; winners become the Eden Disc Golf champions in their divisions. New players welcome in the Novice division.")
add(title="Vicbay to Leentjiesklip guided hike (8 km)",category="nature",start_date="2026-12-10",time="09:00",town="Wilderness",
    venue="Victoria Bay parking area",venue_address="Victoria Bay",price_from="R100",ticket_url=_EN+"84922",source_url=_EN+"84922",source_name="Entry Ninja",
    notes="Guided 8 km hike (271 m elevation) by Venture Butik along the railway line from Victoria Bay through two tunnels, across the Kaaimans River mouth at low tide, past Kaaimans Grotto to Leentjiesklip and the old Wilderness station, then back.",
    lat=-34.0020553,lng=22.5500527,geo_source="event page")
add(title="Crown Berry Colour Ride (5 km bike colour dash)",category="sport",start_date="2027-01-02",time="",town="George",
    venue="The Cornerstone Lifestyle Centre",venue_address="George",price_from="R75",ticket_url=_EN+"84911",source_url=_EN+"84911",source_name="Entry Ninja",
    notes="Crank To Crown Events: 5 km bike colour dash through Redberry Farm with five colour stations (age 12+). Entry Ninja shows two different start times (09:00 and 17:00), so check the time before you go.",
    lat=-33.9553659,lng=22.3952026,geo_source="event page")
add(title="Carols by Candlelight at Redberry Farm",category="concert",start_date="2026-12-22",time="18:00 picnic, 19:00 carols",town="George",
    venue="Redberry Farm",venue_address="Redberry Farm, George",price_from="R35 (children R25)",source_url="https://www.redberryfarm.co.za/whats-on/",source_name="Redberry Farm (What's On)",
    notes="Bring your own candle, picnic and blanket/chair. Guest artist Michael Lindt & Band; hosted by The Good News Bible Church and Christ Church George. Proceeds to Options Care Centre. Ticket sales open 1 December 2026. No dogs.")
add(title="Incognito – a one-woman show with Anita Overcomer",category="arts",start_date="2027-02-12",time="19:00",town="George",
    venue="George Arts Theatre",venue_address="125 York Street, George",price_from="R200",source_url="https://www.toodoo.co.za/incognito-anita-overcomer-george-2027/",source_name="toodoo.co.za",
    notes="Anita Overcomer plays ten characters in a comic-dramatic one-woman show about false identities and the roles people play. Bookings via Webtickets.")
# --- Knysna / Sedgefield / Goukamma ---
add(title="Oakhill Christmas Market",category="market",start_date="2026-12-06",time="10:00-15:00",town="Knysna",venue="The Boatshed, Thesen Harbour Town",venue_address="Thesen Island, Knysna",
    price_from="",source_url=_VK+"oakhill-christmas-market/",source_name="Visit Knysna (official tourism site)",alt_sources=[_KDD],
    notes="Annual Oakhill School community Christmas market under the trees: local stalls (decor, wreaths, art, clothing, gifts), food and drinks, live music from local talent and Oakhill musicians, kids' activities and a festive hamper raffle.")
add(title="TRU Art Gathering (TAG): Exhibition & Christmas Festival",category="arts",start_date="2026-12-04",end_date="2026-12-13",time="Daily 09:00-16:00, some evenings",town="Knysna",
    venue="Knysna Art House & TRU Art Gathering",venue_address="4 Circular Drive, Paradise, Knysna",price_from="",source_url=_VK+"tru-art-gathering-exhibition-christmas-festival/",source_name="Visit Knysna (official tourism site)",
    notes="Week-long Christmas festival and art exhibition with local art, Christmas gifts and creative workshops; tickets sold for individual evening events.")
add(title="Xmas Carols @ TAG with Christiaan Snyman",category="concert",start_date="2026-12-06",time="Arrive 18:00, carols 19:00",town="Knysna",
    venue="TAG – TRU Art Gathering",venue_address="7 Circular Drive, Paradise, Knysna",price_from="R250 (under 12 free)",source_url="https://allevents.in/knysna/xmas-carols-tag/200031106874624",source_name="AllEvents (TAG Tru Art Gathering listing)",
    notes="Intimate evening of Christmas carols with bass-baritone Christiaan Snyman, with wine, platters and the Christmas art exhibition. Limited to 50 guests; bookings essential.")
add(title="Christmas Carols by Candlelight (Knysna Baptist Church)",category="concert",start_date="2026-12-18",time="19:00",town="Knysna",
    venue="Knysna Baptist Church",venue_address="5 Kamdebo Street, Upper Old Place, Knysna",price_from="",source_url="https://stayhappening.com/e/christmas-carols-by-candelight-E2IT03YJ93K",source_name="StayHappening (Knysna Baptist Church listing)",
    notes="Outdoor carols by candlelight. Bring a camping chair and blanket.")
add(title="Christmas Market at Art on Queen (late-night shopping)",category="market",start_date="2026-12-22",time="15:00-20:00",town="Knysna",
    venue="Art on Queen",venue_address="Queen Street, Knysna",price_from="",source_url=_KDD,source_name="Knysna Diary (n2rs.com)",
    notes="Festive evening of late-night Christmas gift shopping. Bring your own drinks. The Knysna Diary lists 22 December; Visit Knysna lists a similar late-night shopping evening at The Queens Court on 15 December.")
add(title="Let It Flow at the River (Blackwaters River Lodge)",category="festival",start_date="2026-12-29",time="10:00-18:00",town="Knysna",
    venue="Blackwaters River Lodge",venue_address="Goukamma, N2 between Knysna and Sedgefield",price_from="R235",ticket_url="https://tkkt.co.za/e/let-it-flow-at-the-river",
    source_url=_VK+"flow-at-the-river/",source_name="Visit Knysna (official tourism site)",alt_sources=["https://tkkt.co.za/e/let-it-flow-at-the-river",_KDD],
    notes="Riverside festival of food, wine (ESC Wines tasting), gin and craft beer, live music, lifestyle shopping and activities for all ages. Flow, Teen Flow and Mini Flow tickets on TKKT.")
add(title="NYE – Juicy in the Jungle (Rafiki's Garden)",category="concert",start_date="2026-12-31",time="18:00 till late",town="Knysna",
    venue="Rafiki's Garden",venue_address="9 Spring Street, Knysna",price_from="R200 online (R250 at the door)",source_url="https://stayhappening.com/e/nye-juicy-in-the-jungle-E2IT03UVVXR",source_name="StayHappening (Rafiki's Garden listing)",
    notes="Tropical-themed New Year's Eve party by Bloms Entertainment; DJ line-up to be announced. Entry includes BYOB corkage.")
# --- Plettenberg Bay / Nature's Valley ---
add(title="WLDR Beer Mile 2026",category="sport",start_date="2026-12-11",time="17:45",town="Plettenberg Bay",venue="The WLDR Beer Mile (The Trail Shop)",venue_address="Green Point Avenue, Plettenberg Bay",
    price_from="R180",ticket_url="https://wldr.howler.co.za/beermile2026",source_url="https://wldr.howler.co.za/beermile2026",source_name="Howler",
    notes="Beer mile: down a beer and run 400 m, four times. 18+ only. Parking at The Trail Shop or across the road.")
add(title="Plett Street Mile (2nd)",category="funrun",start_date="2026-12-20",time="",town="Plettenberg Bay",venue="Robberg 1 Beach to Central Beach",price_from="",
    source_url=_KDD,source_name="Knysna Diary (n2rs.com)",
    notes="Timed street mile from one beach to another, under ASWD/ASA rules, for all ages from U9 to over-60s.")
add(title="Fun in the Sun Beach Volleyball Showdown (Stanley Island)",category="sport",start_date="2026-12-20",time="",town="Plettenberg Bay",venue="Stanley Island",price_from="",
    source_url=_KDD,source_name="Knysna Diary (n2rs.com)",
    notes="Beach volleyball tournament with timed rounds and eliminations, prizes for the top three teams and best dressed, plus cocktails and DJs.")
add(title="Nature's Valley Christmas Market (5th)",category="market",start_date="2026-12-21",time="09:00-15:00",town="Nature's Valley",venue="Phyl Martin Park",price_from="",
    source_url=_KDD,source_name="Knysna Diary (n2rs.com)",
    notes="Local artisan vendors, organic fruit and veg, breads, rusks, oils and jams, jewellery, clothing, art, toys and food stalls.")
add(title="Float Day (8th) – Stanley Island",category="festival",start_date="2026-12-31",time="",town="Plettenberg Bay",venue="Stanley Island",price_from="",
    source_url=_KDD,source_name="Knysna Diary (n2rs.com)",
    notes="Float down to the beach bar on anything that floats: prizes for the most outrageous flotation device and the three fastest floaters, with live music and DJs all day.")
# --- Oudtshoorn ---
# --- Wider coast ---
add(title="Cruiser Country Meats New Year Run (14 km & 7 km trail)",category="funrun",start_date="2027-01-02",time="07:00",town="Kleinmond",
    venue="Honingklip Farm",venue_address="Botrivier Road, Kleinmond",price_from="R250",ticket_url=_EN+"84915",source_url=_EN+"84915",source_name="Entry Ninja",
    notes="New Year trail run on Honingklip Farm: Long (14 km) and Short (7 km).",lat=-34.2881409,lng=19.1513693,geo_source="event page")

# ---- 2026-11-30 sweep (Visit Knysna / Visit Mossel Bay tourism calendars) ----
add(title="Late Night Shopping at The Queens Court",category="market",start_date="2026-12-15",time="15:00-20:00",town="Knysna",venue="Art on Queen",price_from="",ticket_url="",source_url="https://www.visitknysna.co.za/whats-on/events/late-night-shopping-at-the-queens-court/",source_name="Visit Knysna",alt_sources=[],notes="Festive late-night shopping evening at The Queen, Knysna. Bring your own drinks.")
add(title="The Gift Fair – Knysna",category="market",start_date="2026-12-11",end_date="2026-12-20",time="Weekdays 09:00-17:00; weekends & public holidays 09:00-14:00",town="Knysna",venue="1 Waenhout Avenue",venue_address="1 Waenhout Avenue, Knysna",price_from="Free entry",ticket_url="",source_url="https://www.visitknysna.co.za/whats-on/events/the-gift-fair-knysna/",source_name="Visit Knysna",alt_sources=[],notes="Curated Christmas gift market with small Western Cape businesses, kids' craft activities, Bread School and coffee bar.")
add(title="Simola Twilight Trail Run (6 km & 12 km)",category="funrun",start_date="2026-12-22",time="Registration 18:00, start 19:00",town="Knysna",venue="Simola Hotel, Country Club & Spa",price_from="R80",ticket_url="https://www.wannado.co.za/simola-night-trail-run",source_url="https://www.visitknysna.co.za/whats-on/events/simola-twilight-trail-run/",source_name="Visit Knysna",alt_sources=[],notes="Evening trail run on the Simola estate, 6 km or 12 km; adults R120, kids and pensioners R80. Bring a headlamp.")
add(title="Christmas Pop-Up Market",category="market",start_date="2026-12-16",time="09:00-14:00",town="Knysna",venue="Knysna Angling and Diving Club",price_from="",ticket_url="",source_url="https://www.visitknysna.co.za/whats-on/events/christmas-pop-up-market/",source_name="Visit Knysna",alt_sources=[],notes="Waterside Christmas pop-up market by Event Co. Studio, with food and a bar open to all.")
add(title="Topper Championship Final 2026",category="sport",start_date="2026-12-05",time="10:00-14:00",town="Mossel Bay",venue="Santos Beach",price_from="",ticket_url="",source_url="https://visitmosselbay.co.za/event/topper-championship-final-2026/",source_name="Visit Mossel Bay (tourism calendar)",alt_sources=[],notes="Topper dinghy championship final hosted by Mossel Bay Sailing Club.")

# ---------------- Weekly refresh 7 Dec 2026 ----------------
# Hand-checked on the source URL the same day (7 Dec 2026). Nothing invented; conflicts are noted.
KD_DEC="https://www.n2rs.com/knysna/knysna-diary-december.html"
KD_JAN="https://www.n2rs.com/knysna/knysna-diary-january.html"
STB="https://mystilbaai.co.za/events/"
VG="https://visitgeorge.co.za/event/"
# --- Knysna Diary (n2rs.com), December/January 2027 pages ---
add(title="Summer Festival & Market at Die Wandelpad",category="market",start_date="2026-12-10",end_date="2026-12-24",time="09:00-21:00",town="Groot Brak",venue="Die Wandelpad",venue_address="Great Brak River",price_from="",ticket_url="",source_url=KD_DEC,source_name="Knysna Diary (n2rs.com)",alt_sources=[],notes="Holiday market with local stalls in a garden setting, plus creative evenings, live entertainment and a restaurant. Phone 082 803 4493.")
add(title="Summer Christmas Concert at Blackwaters River Lodge (Afroquartez & Resound Community Choir)",category="concert",start_date="2026-12-15",time="",town="Knysna",venue="Blackwaters River Lodge",venue_address="Goukamma, Knysna",price_from="",ticket_url="",source_url=KD_DEC,source_name="Knysna Diary (n2rs.com)",alt_sources=[],notes="Open-air Christmas evening by the river with Afroquartez, the Resound Community Choir and surprise performers.")
add(title="Let the Festive Lights Shine – Knysna festive lights switch-on",category="community",start_date="2026-12-16",time="",town="Knysna",venue="Main Road / Memorial Square",venue_address="Main Road, Knysna",price_from="",ticket_url="",source_url=KD_DEC,source_name="Knysna Diary (n2rs.com)",alt_sources=[],notes="Knysna's Executive Mayor and Santa switch on the festive season lights on Main Road; a family evening of festive cheer.")
add(title="Rocking the Decades (6th) – Sedgefield Lions",category="concert",start_date="2026-12-16",time="",town="Sedgefield",venue="Lions Clubhouse, Village Green",venue_address="Village Green, Sedgefield",price_from="",ticket_url="",source_url=KD_DEC,source_name="Knysna Diary (n2rs.com)",alt_sources=[],notes="Music through the decades, with craft beer, craft stalls and food stalls.")
add(title="Toys for Joy Ride (4th) – Plett",category="community",start_date="2026-12-19",time="",town="Plettenberg Bay",venue="Checkers, Plettenberg Bay Mall to Central Beach and back",venue_address="Plettenberg Bay Mall, Plettenberg Bay",price_from="",ticket_url="",source_url=KD_DEC,source_name="Knysna Diary (n2rs.com)",alt_sources=["https://plettjoyride.co.za/"],notes="Charity toy run for motorcyclists of all kinds: toys are strapped to bikes and paraded from the mall to Central Beach for underprivileged children.")
add(title="Carols by Candlelight on Central Beach (Plett)",category="community",start_date="2026-12-19",time="From sunset",town="Plettenberg Bay",venue="Central Beach",venue_address="Central Beach, Plettenberg Bay",price_from="Free (donations)",ticket_url="",source_url=KD_DEC,source_name="Knysna Diary (n2rs.com)",alt_sources=[],notes="Annual beach carol service: bring a picnic and a chair; candles available for a donation. Starts when the sun sets.")
add(title="Sedgefield Lions Carols by Candlelight (Village Green)",category="community",start_date="2026-12-22",time="",town="Sedgefield",venue="Sedgefield Lions Club House, Village Green",venue_address="Village Green, Sedgefield",price_from="Free entry",ticket_url="",source_url=KD_DEC,source_name="Knysna Diary (n2rs.com)",alt_sources=[],notes="Carols with Ken & Felicity Ironside and their Herald Angels; bring a picnic and blankets/chairs. Candles for an optional donation; gingerbread-house raffle.")
add(title="NVT Multi-Sport Event (swim, cycle & beach run)",category="funrun",start_date="2026-12-23",time="",town="Nature's Valley",venue="Nature's Valley",venue_address="Nature's Valley",price_from="",ticket_url="",source_url=KD_DEC,source_name="Knysna Diary (n2rs.com)",alt_sources=["https://nvt.org.za/natures-valley-multi-sport-event/"],_img="https://nvt.org.za/wp-content/uploads/2024/04/16-1024x234.webp",notes="Family fun triathlon raising funds for the Nature's Valley Trust: 400 m swim, 12 km or 7 km cycle and a 3 km beach run.")
add(title="Knysna Splash Duck Race",category="community",start_date="2027-01-02",time="14:00",town="Knysna",venue="Knysna Quays Yacht Bridge (Knysna Waterfront)",venue_address="Knysna Quays, Knysna",price_from="R60 per duck",ticket_url="https://knysnasplash.co.za/",source_url="https://www.visitknysna.co.za/whats-on/events/knysna-rotary-splash-festival/",source_name="Visit Knysna",alt_sources=[KD_JAN],notes="Knysna Rotary's rubber-duck race down the Waterfront channel (prizes R5000/R3000/R2000; R50 per duck for 5 or more). Same day as the Splash Float; proceeds go to Rotary's safe-swimming initiative.",_img="https://www.visitknysna.co.za/wp-content/uploads/2026/12/Splash-Festival27.jpg")
# --- My Stilbaai (Stilbaai events list) ---
add(title="Stilbaai Kersmark (Christmas market)",category="market",start_date="2026-12-09",end_date="2026-12-30",time="",town="Still Bay",venue="White tent, Main Road West (Hoofweg-wes)",venue_address="Hoofweg-wes, Stilbaai",price_from="",ticket_url="",source_url=STB,source_name="My Stilbaai",alt_sources=[],notes="Holiday Christmas market in the white tent on Main Road West.")
add(title="Jongensfontein Kersmark (Christmas market)",category="market",start_date="2026-12-19",time="",town="Still Bay",venue="Jongensfontein Caravan Park Beach",venue_address="Jongensfontein",price_from="",ticket_url="",source_url=STB,source_name="My Stilbaai",alt_sources=[],notes="Christmas market at the Jongensfontein caravan park beach.")
add(title="Handwerkmark (craft market) at the Gereformeerde Kerk, Stilbaai",category="market",start_date="2026-12-21",end_date="2026-12-24",time="",town="Still Bay",venue="Gereformeerde Kerk",venue_address="Reservoir Street, Stilbaai",price_from="",ticket_url="",source_url=STB,source_name="My Stilbaai",alt_sources=[],notes="Pre-Christmas handcraft market.")
add(title="Jongensfontein Straatmyl (street mile)",category="funrun",start_date="2026-12-27",time="08:00",town="Still Bay",venue="3 Pikkewyne, Jongensfontein",venue_address="Jongensfontein",price_from="",ticket_url="",source_url=STB,source_name="My Stilbaai",alt_sources=[],notes="Street mile at Jongensfontein; entries online.")
add(title="Annual Preekstoel Car Show",category="sport",start_date="2026-12-27",time="",town="Still Bay",venue="Preekstoel Camping",venue_address="Preekstoel, Stilbaai",price_from="R40",ticket_url="",source_url=STB,source_name="My Stilbaai",alt_sources=[],notes="Car show with sound-off, rev-off, best wheels, best interior and best old-school classes. R50 per show vehicle, R40 per vehicle for the day. Phone 082 263 3527 / 082 476 5437.")
# --- Visit Mossel Bay ---
add(title="Adam Tas live at ReedValley",category="concert",start_date="2026-12-28",time="20:00-22:00",town="Mossel Bay",venue="ReedValley",venue_address="ReedValley Farm, R327, Mossel Bay",price_from="R250",ticket_url="https://www.reedvalley.com/ots/order.php?vendor=1&show=917",source_url="https://visitmosselbay.co.za/event/adam-tas-at-reedvalley/",source_name="Visit Mossel Bay (tourism calendar)",alt_sources=[],notes="Summer evening concert among the vineyards, with food stalls and wine.")
# --- Visit George (George Festival 2026 programme) ---
add(title="Italian Film Festival at Il Giardino (George Festival)",category="film",start_date="2026-12-15",time="",town="George",venue="Il Giardino, Garden Route Botanical Garden",venue_address="49 Caledon Street, George",price_from="",ticket_url="",source_url=VG+"italian-flim-festival-festive-season/",source_name="Visit George (official tourism site)",alt_sources=[],notes="Italian cinema evening presented with the George Arts, Culture and Sports Festival. Phone 044 874 7527.",_img="https://visitgeorge.co.za/wp-content/uploads/2026/12/473445539_122197595750082561_1052674307977043651_n.jpg")
add(title="Holly Jolly Catan League – Festival of Games",category="community",start_date="2026-12-12",end_date="2026-12-16",time="",town="George",venue="Outeniqua Lifestyle Centre",venue_address="Outeniqua Lifestyle Centre, George",price_from="",ticket_url="",source_url=VG+"holly-jolly-catan-league-festival-of-games/",source_name="Visit George (official tourism site)",alt_sources=[],notes="Festive Catan board-game league hosted by Eden Toys at the Festival of Games; booking required.",_img="https://visitgeorge.co.za/wp-content/uploads/2026/12/734472418_122223487682566769_4226700410991438692_n.jpg")
add(title="The Jingle Bell Jigsaw Race – Festival of Games",category="community",start_date="2026-12-12",end_date="2026-12-16",time="10:00-16:30",town="George",venue="Outeniqua Lifestyle Centre",venue_address="Outeniqua Lifestyle Centre, George",price_from="",ticket_url="",source_url=VG+"44723/",source_name="Visit George (official tourism site)",alt_sources=[],notes="Family puzzle-building competition by Eden Toys with prizes; booking required.",_img="https://visitgeorge.co.za/wp-content/uploads/2026/12/695793074_122218208468566769_2299395026033037574_n.jpg")
add(title="Kaskar Adventure Soapbox Racing (George Festival)",category="sport",start_date="2026-12-12",end_date="2026-12-16",time="09:00-15:00",town="George",venue="Blanco Sport Ground & Pacaltsdorp Sport Grounds",venue_address="Blanco, George",price_from="Free",ticket_url="",source_url=VG+"kaskar-adventure-soapbox-racing-competition/",source_name="Visit George (official tourism site)",alt_sources=[],notes="Grand Prix-style soapbox relay racing for learners aged 10-15 (teams of 2-4); free for participants and spectators.",_img="https://visitgeorge.co.za/wp-content/uploads/2026/12/934410593_1126924350103638_3920308777638414318_n-2.jpg")
add(title="Conville Aquatics Water Safety Festival 2026",category="community",start_date="2026-12-14",end_date="2026-12-16",time="09:00-16:00",town="George",venue="Conville Municipal Swimming Pool",venue_address="Conville, George",price_from="",ticket_url="",source_url=VG+"conville-aquatics-water-safety-festival-2026/",source_name="Visit George (official tourism site)",alt_sources=[],notes="Community water-safety and drowning-prevention festival for children and families (George Festival).",_img="https://visitgeorge.co.za/wp-content/uploads/2026/12/Conville-Swimming.jpg")
add(title="Crown Classic Cycle Tour",category="sport",start_date="2026-12-13",time="",town="George",venue="The Cornerstone Lifestyle Centre",venue_address="Cornerstone Lifestyle Centre, George",price_from="",ticket_url="",source_url=VG+"crown-classic-cycle-tour/",source_name="Visit George (official tourism site)",alt_sources=["http://www.edencycling.co.za"],notes="Organised road cycling tour on scenic George routes for riders of all levels.",_img="https://visitgeorge.co.za/wp-content/uploads/2026/12/886726429_1740941218034055_4716792754946425071_n.jpg")
# --- George Herald What's On ---
add(title="Gobi Hybrid Games 2027 (team fitness race)",category="sport",start_date="2027-02-27",time="07:00",town="George",venue="Rosemoor Athletics Field",venue_address="Rosemoor, George",price_from="",ticket_url="",source_url="https://www.georgeherald.com/Whatson",source_name="George Herald (What's On)",alt_sources=[],notes="Team fitness race for pairs: run 1 km, work a station, repeat eight times. Men, Women or Mixed; full or half race.")
# --- Wider coast ---
add(title="Christmas seafood buffet at De Vette Mossel Hermanus",category="festive",start_date="2026-12-25",time="Lunch 12:00; dinner 18:30",town="Hermanus",venue="De Vette Mossel Hermanus",venue_address="Prawn Flats, Klein River Lagoon, Hermanus",price_from="R625",ticket_url="https://book.withnovel.com/de-vette-mossel-hermanus",source_url="https://www.food-blog.co.za/christmas-seafood-buffet-by-the-lagoon-at-de-vette-mossel-hermanus/",source_name="FoodBlog Cape Town",alt_sources=[],notes="Christmas Day seafood buffet by the lagoon: adults R625, high school R570, primary R350, pre-school R195, under-3s free.")
add(title="Sanlam 10 km (10 km & 5 km)",category="funrun",start_date="2027-02-24",time="18:00",town="Cape Town",venue="Sanlam Head Office",venue_address="Strand Road, Bellville",price_from="",ticket_url="",source_url="https://runningcalendar.co.za/events/sanlam-10km",source_name="RunningCalendar.co.za",alt_sources=[],notes="Evening 10 km road race and 5 km in Bellville. Entries not open yet (7 Dec 2026).")
add(title="Dan Luyt 15 km Road Race",category="funrun",start_date="2027-02-28",time="06:00",town="Cape Town",venue="Ipic Aurora Shopping Centre",venue_address="Patterson Street, Aurora, Durbanville",price_from="",ticket_url="",source_url="https://runningcalendar.co.za/events/dan-luyt-15km-road-race",source_name="RunningCalendar.co.za",alt_sources=[],notes="15 km road race in Durbanville. Entries not open yet (7 Dec 2026).")
add(title="Spartan Harriers Firgrove Challenge (21.1 / 10 / 5 km)",category="funrun",start_date="2027-02-06",time="05:45",town="Cape Town",venue="Cape Academy of Maths, Science and Technology",venue_address="Constantia, Cape Town",price_from="",ticket_url="",source_url="https://runningcalendar.co.za/events/spartan-harriers-firgrove-challenge",source_name="RunningCalendar.co.za",alt_sources=[],notes="Half marathon, 10 km, 5 km and 10 km walk. Entries not open yet (7 Dec 2026).")

# ---------------- Weekly venue watch 7 Dec 2026 ----------------
# Checked the same day on Webtickets and the gardenroute.com events calendar. Nothing invented.
_GRE="https://www.gardenroute.com/wizard-of-oz---pantomime-adventure-from-5th-dec-2026-till-19th-dec-2026_event_op_view_id_3954"
_WOZ="https://www.webtickets.co.za/v2/event.aspx?itemid=1602663500"
add(title="The Wizard of Oz – A Pantomime Adventure (The George Society of Arts)",category="arts",start_date="2026-12-09",end_date="2026-12-19",
    occurrences=["2026-12-09","2026-12-10","2026-12-11","2026-12-16","2026-12-17","2026-12-18","2026-12-19"],
    recurrence="Wed-Fri 19:00 (9-11 and 16-18 Dec); Sat 19 Dec 10:00 and 14:00",time="19:00",town="George",
    venue="The George Arts Theatre",venue_address="The George Arts Theatre, 125 York Street, George Central",lat=-33.956066,lng=22.457985,geo_source="venue (as other George Arts Theatre listings)",
    price_from="R120",ticket_url=_WOZ,source_url=_WOZ,source_name="Webtickets",alt_sources=[_GRE],
    notes="Family pantomime by The George Society of Arts. Webtickets lists Wed-Fri 19:00 on 9-11 and 16-18 Dec plus Sat 19 Dec at 10:00 and 14:00 (R120-R150). The gardenroute.com listing gives the run as 5-19 Dec.")

# ---------------- Weekly refresh 14 Dec 2026 ----------------
# Hand-checked on the source URL the same day (14 Dec 2026). Nothing invented; gaps are left empty and conflicts are noted.
_VMB="https://visitmosselbay.co.za/event/"
_VG14="https://visitgeorge.co.za/"
_KD14="https://www.knysna.n2rs.com/knysna-diary-december.html"
add(title="Paradisco – On The Island (Stanley Island, Plett)",category="concert",start_date="2026-12-27",time="12:00-21:00",town="Plettenberg Bay",
    venue="Island Beach Bar, Stanley Island",venue_address="Stanley Island, Plettenberg Bay",price_from="R750",
    ticket_url="https://paradisco.howler.co.za/paradisco27dec26",source_url="https://paradisco.howler.co.za/paradisco27dec26",source_name="Howler",
    notes="Disco-to-house day party on Stanley Island in the Keurbooms lagoon. Line-up: The Disco Pirates, Abby Nurock, Roz, Dean Fuel, Kal C, Kix. No under-23s. From R750 on Howler.",
    _img="https://d1as2iufift1z3.cloudfront.net/rails/active_storage/blobs/proxy/eyJfcmFpbHMiOnsiZGF0YSI6MjY3OTcyLCJwdXIiOiJibG9iX2lkIn19--9e5829b1afb731623f4663f2a888051fe303f5fe/PDPLETT26_Lineup_16x9.png")
add(title="Brinkley's River Village Christmas Market",category="market",start_date="2026-12-16",end_date="2026-12-23",time="09:00-14:00",town="Klein Brak",
    venue="Brinkley's River Village",venue_address="R102, Klein Brak River, Mossel Bay",price_from="",ticket_url="",
    source_url=_VMB+"brinkleys-christmas-market-2/",source_name="Visit Mossel Bay (tourism calendar)",
    notes="Daily Christmas market with local makers, artisan goods, handmade gifts and festive treats. The description says 16-23 December; the calendar also shows daily entries to 25 December, so check before going on 24/25 Dec.",
    _img="https://visitmosselbay.co.za/wp-content/uploads/2026/12/939708613_1152450477711123_3299247201014158679_n.webp")
add(title="Diaz Beach Bash opening day",category="festival",start_date="2026-12-16",time="12:00-22:00",town="Mossel Bay",
    venue="Diaz Hotel and Resort (beach tent)",venue_address="1 Beach East Boulevard, Die Voor Bay, Mossel Bay",price_from="Free entry",ticket_url="",
    source_url=_VMB+"diaz-beach-bash-is-opening/",source_name="Visit Mossel Bay (tourism calendar)",
    notes="The Diaz Beach Bash summer tent opens on 16 December and then runs daily from 12:00. DJs include DJ Blertsie, DJ Elster, Justin Vega, DJ Dustin, Diewies, &You, DJ Fusion, Ian Luke and Afrikaans Wil Dans. Free entry to the tent; bars inside and at Pirates Bar.",
    _img="https://visitmosselbay.co.za/wp-content/uploads/2026/12/whatsapp-image-2026-12-08-at-13.47.57.webp")
add(title="Gourikwa Lighthouse Tour",category="nature",start_date="2026-12-18",end_date="2027-01-06",occurrences=["2026-12-18","2026-12-22","2026-12-29","2027-01-06"],
    recurrence="18, 22 and 29 Dec and 6 Jan, 10:00-12:00",time="10:00-12:00",town="Mossel Bay",
    venue="Gourikwa Coastal Nature Reserve",venue_address="Gourikwa Nature Reserve, Gouritsmond area",price_from="",ticket_url="",
    source_url=_VMB+"gourikwa-lighthouse-tour/",source_name="Visit Mossel Bay (tourism calendar)",
    notes="Guided lighthouse tour in Gourikwa Coastal Nature Reserve: coastal views and the lighthouse's history. Minimum 6 people per group; use your own transport to the lighthouse. Book: 087 702 9126, WhatsApp 072 116 8074, info@gourikwa.co.za.",
    _img="https://visitmosselbay.co.za/wp-content/uploads/2026/12/gourikwa-lighthouse-tour-2026.jpg")
add(title="Crimes and Ghosts Tour (Dias Museum)",category="arts",start_date="2026-12-18",time="18:00-20:00",town="Mossel Bay",
    venue="Dias Museum",venue_address="1 Market Street, Mossel Bay",price_from="",ticket_url="",
    source_url=_VMB+"crimes-and-ghosts-tour/",source_name="Visit Mossel Bay (tourism calendar)",
    notes="Evening crimes-and-ghosts walking tour starting at the Dias Museum. No further details on the listing.",
    _img="https://visitmosselbay.co.za/wp-content/uploads/2026/12/ghost-walk-11th-dec-26-south-cape-promotions.jpg")
add(title="Diana Fouche live at iL Mazzo / Pizza e Vino (Hartenbos)",category="concert",start_date="2026-12-18",time="18:00-21:00",town="Hartenbos",
    venue="iL Mazzo (Pizza e Vino), Hartenbos Seefront",venue_address="Hartenbos Seefront, Hartenbos",price_from="",ticket_url="",
    source_url=_VMB+"diana-fouche-il-mazzo/",source_name="Visit Mossel Bay (tourism calendar)",notes="Live music evening.",
    _img="https://visitmosselbay.co.za/wp-content/uploads/2026/12/diana-fouche-18-december-pizza-e-vino-from-18h00-to-21h00.jpg")
add(title="Leana Lee live at Pizza e Vino (Hartenbos)",category="concert",start_date="2026-12-19",time="18:00-21:00",town="Hartenbos",
    venue="Pizza e Vino, Hartenbos Seefront",venue_address="156 Paardekraal Ave, Hartenbos",price_from="",ticket_url="",
    source_url=_VMB+"leana-lee-at-pizza-e-vino/",source_name="Visit Mossel Bay (tourism calendar)",
    notes="Live music: pop, country, rock classics, Afrikaans contemporary and easy listening.",
    _img="https://visitmosselbay.co.za/wp-content/uploads/2026/12/leanna-lee-at-pizza-e-vino-19th-dec-26.jpg")
add(title="Oewerstraat Christmas Lights (25 years)",category="community",start_date="2026-12-07",end_date="2027-01-02",time="Daily 19:00-22:00",town="George",
    venue="Oewerstraat, Twee Rivieren",venue_address="Oewerstraat, Twee Rivieren, George",price_from="Free entry",ticket_url="",
    source_url="https://www.oewerstraat.co.za/",source_name="Oewerstraat Christmas (official site)",
    alt_sources=["https://www.georgeherald.com/News/Article/Local-News/oewerstraat-se-liggies-bring-weer-kersvreugde-202612090122",_KD14],
    notes="George's 25-year street Christmas lights tradition: about 60 homes in Oewerstraat (and this year also Spruitstraat and Skuinsstraat), lights daily 19:00-22:00, lucky draws and family fun. Official kick-off Monday 14 December (George Herald). Main beneficiary this year: NSRI.",
    _img="https://www.oewerstraat.co.za/images/Oewerstraat_Og_2026.jpg")
add(title="Bloukrans Road Run (16 km, Bloukrans Pass to Nature's Valley)",category="funrun",start_date="2026-12-19",time="08:30",town="Nature's Valley",
    venue="Bloukrans Pass (Eastern Cape side, near Coldstream) to Nature's Valley",venue_address="Bloukrans Pass, R102",price_from="",
    ticket_url="https://ticketbee.co.za/events/249115477014487040",source_url="https://ticketbee.co.za/events/249115477014487040",source_name="Ticketbee (Cape Sport Co)",alt_sources=[_KD14],
    notes="16 km self-timed road run by Cape Sport Co: down and up Bloukrans Pass, then down Nature's Valley Pass to the finish in Nature's Valley. Registration 07:15-08:15 at the start, start 08:30, 3-hour cut-off. Roads stay open; no transport to the start.",
    _img="https://cdn.ticketbee.co.za/262825882559717381")
add(title="Nature's Valley Trail Challenge (7 km Salt River Loop)",category="funrun",start_date="2026-12-31",time="07:30",town="Nature's Valley",
    venue="4th Beach, Nature's Valley",venue_address="Lagoon Drive, Nature's Valley",price_from="R150",
    ticket_url="https://ticketbee.co.za/events/249132988162379776",source_url="https://ticketbee.co.za/events/249132988162379776",source_name="Ticketbee (Cape Sport Co)",alt_sources=[_KD14],
    notes="Second edition: 7 km trail loop starting at 4th Beach and finishing on the grass next to Nature's Valley Trust. Briefing 07:15, start 07:30, prizegiving about 09:00. Entry R150, limited spots.",
    _img="https://cdn.ticketbee.co.za/249126415952257029")
add(title="Sedgefield Santa Parade",category="community",start_date="2026-12-24",time="",town="Sedgefield",venue="Sedgefield (town streets)",venue_address="",price_from="Free",ticket_url="",
    source_url=_KD14,source_name="Knysna Diary (n2rs.com)",alt_sources=["https://www.facebook.com/events/1620378435874660/"],
    notes="Santa and his elves (and the Grinch) parade through Sedgefield on Christmas Eve handing out sweets. Time not given on the diary listing.")
add(title="Summer Jazz Festival (George Festival)",category="festival",start_date="2026-12-16",time="12:00-20:00",town="George",
    venue="Kaptein Dikkop Amphitheatre, Pacaltsdorp",venue_address="Pacaltsdorp, George",price_from="",ticket_url="",
    source_url="https://visitgeorge.co.za/event/summer-jazz-festival-festive-season/",source_name="Visit George (official tourism site)",alt_sources=[_KD14],
    notes="Jazz performers and entertainment as part of the George Festival. Contact 073 364 0129.",
    _img="https://visitgeorge.co.za/wp-content/uploads/2026/12/front-jazz.jpg")
add(title="Die Nataniël Kerskonsert – George",category="concert",start_date="2026-12-15",time="19:00",town="George",
    venue="George Town Hall (Stadsaal)",venue_address="York Street, George",price_from="R250",
    ticket_url="https://www.seatme.co.za/events/die-natanil-kerskonsert-george",source_url="https://www.seatme.co.za/events/die-natanil-kerskonsert-george",source_name="Seatme",
    alt_sources=["https://nataniel.co.za/shows/","https://visitgeorge.co.za/event/die-nataniel-kerskonsert-george/"],
    notes="Nataniël's annual Christmas concert of stories and music with Steinway pianist Charl du Plessis (Afrikaans). 90 minutes, no interval, no children under 14. General access R250.",
    _img="https://visitgeorge.co.za/wp-content/uploads/2026/12/903770101_1707558460739788_2975499868337843729_n.jpg")
add(title="Christmas Day Lunch at Views Boutique Hotel & Spa",category="festive",start_date="2026-12-25",time="12:00-15:00",town="Wilderness",
    venue="Views Boutique Hotel & Spa",venue_address="Wilderness",price_from="R995 pp",ticket_url="",
    source_url=_VG14+"christmas-lunch-views-boutique-hotel-and-spa/",source_name="Visit George (festive deals)",
    notes="Four-course Christmas Day lunch with a harvest table, starters, a choice of mains and festive desserts, overlooking the Wilderness coast. R995 per adult, R498 children under 12, children 3 and under free.",
    _img="https://visitgeorge.co.za/wp-content/uploads/2026/12/Untitled-Design-25-1.jpg")
add(title="Christmas Harvest Table Lunch at Oubaai Hotel Golf & Spa",category="festive",start_date="2026-12-25",time="11:30",town="George",
    venue="The Ballroom, Oubaai Hotel Golf & Spa",venue_address="Oubaai, Herolds Bay, George",price_from="R630 pp",ticket_url="",
    source_url=_VG14+"christmas-lunch-oubaai/",source_name="Visit George (festive deals)",
    notes="Festive harvest-table lunch with roasts, seasonal sides and Christmas desserts in The Ballroom. R630 per adult, R350 per child (4-12).",
    _img="https://visitgeorge.co.za/wp-content/uploads/2026/12/Untitled-Design-23-1.jpg")
add(title="Christmas Day Lunch at Premier Express Inn George",category="festive",start_date="2026-12-25",time="",town="George",
    venue="Premier Express Inn George",venue_address="George",price_from="",ticket_url="",
    source_url=_VG14+"christmas-lunch-premier-express-inn/",source_name="Visit George (festive deals)",
    notes="Festive Christmas Day lunch. Time and price not given on the listing; contact the hotel.",
    _img="https://visitgeorge.co.za/wp-content/uploads/2026/12/Untitled-Design-29-1.jpg")
add(title="Hope Family Christmas services",category="community",start_date="2026-12-24",end_date="2026-12-25",occurrences=["2026-12-24","2026-12-25"],
    recurrence="24 Dec 18:00; 25 Dec 08:00, 09:15 and 10:30",time="24 Dec 18:00; 25 Dec 08:00 | 09:15 | 10:30",price_from="Free",ticket_url="",
    source_url="https://hopefamily.org/christmas-at-hf/",source_name="Hope Family / Hope Church George (official site)",alt_sources=[HOPE],
    notes="Christmas Eve and Christmas Day services at Hope Church George: worship, a Gospel message, photo booths, sweet treats and Christmas inflatables. Holiday Sunday services are at 09:00, 10:30 and 18:00 from 13 Dec 2026 to 3 Jan 2027.",
    _img="https://hopefamily.org/wp-content/uploads/2026/12/Christmas-Services-01.jpg",**HOPE_VEN)
add(title="Hoekwil Half-Marathon (21.1 / 10 / 3 km)",category="funrun",start_date="2027-05-08",time="08:00",town="Hoekwil",
    venue="NG Church Hoekwil",venue_address="Hoekwil",price_from="",ticket_url="",
    source_url="https://runningcalendar.co.za/events/hoekwil-road-race",source_name="RunningCalendar.co.za",
    notes="Half marathon, 10 km and 3 km from NG Church Hoekwil. Half-marathon cut-off 11:30. Entry fees and online entries for 2027 not published yet (14 Dec 2026).")
add(title="Versus Vibe Run (21.1 km & 10 km)",category="funrun",start_date="2027-02-27",time="06:00",town="Stellenbosch",
    venue="Blaauwklippen Wine Estate",venue_address="Blaauwklippen, Stellenbosch",price_from="",ticket_url="",
    source_url="https://runningcalendar.co.za/events/versus-vibe-run",source_name="RunningCalendar.co.za",
    notes="10 km road race (06:00) and half marathon (06:30) at Blaauwklippen. Online entries open; fees TBC.")
# Venture Butik guided hikes and Jakhals Events (Entry Ninja; times converted from UTC to SAST)
_VB="Guided outing by Venture Butik (Entry Ninja). "
for _id,_t,_d,_tm,_town,_ven,_adr,_p,_la,_lo,_n in [
 ("85009","Herolds Bay Nature Reserve Meander (guided hike)","2026-12-15","08:00-11:30","George","Heroldsbaai Kafee","109 Skimmelkrans Ln, Herolds Bay","R150",-34.053296,22.3909009,"Herolds Bay meander."),
 ("84958","Botanical Garden to The Cross night hike (8 km)","2026-12-16","17:30-21:00","George","Garden Route Botanical Garden","49 Caledon St, Campher's Drift, George","R150",-33.9478922,22.4636867,"The Cross, Sungazer 8 km night hike and picnic."),
 ("84959","Beach to Touws 9 km Hike & Row","2026-12-17","08:00-12:00","Wilderness","Fairy Knowe","1 Dumbleton Cres, Wilderness","R450",-33.9941523,22.6013897,"Hike and row on the Touws River."),
 ("84960","Pepsi Pools swim & picnic (guided walk)","2026-12-18","09:00-12:00","George","Saasveld","Saasveld, George","R100",-33.95,22.533333,"Walk to the Pepsi Pools for a swim and picnic."),
 ("84961","Bloudam Adventure & pancakes (guided hike)","2026-12-19","08:00-11:30","George","Old Toll House, Montagu Pass","Malgaekraal farm, N9, George","R150",-33.9186974,22.4165002,"Bloudam adventure with pancakes."),
 ("85010","Chronicles of Narnia: Beyond the Hidden Valley (guided hike)","2026-12-21","07:00-12:30","George","Trail Kiosk @ Ground Zero","Van Riebeek Gardens, Heatherlands, George","R195",-33.9468783,22.4572772,"Themed forest hike."),
 ("84956","Outeniqua Game Farm Hike & Kloofing","2026-12-22","08:00-12:00","Mossel Bay","Outeniqua Game Farm","R328, Ruiterbos, Mossel Bay","R180",-33.9947301,22.053228,"Hike and kloofing at Outeniqua Game Farm."),
 ("85011","Vicbay to Leentjiesklip guided hike (8 km)","2026-12-23","08:00-11:30","Wilderness","Victoria Bay","Victoria Bay","R150",-34.0041652,22.5474776,"Vicbay to Leentjiesklip along the coast."),
 ("85012","Loeriebos 10 km Forest Hike","2026-12-24","08:00-12:00","George","Trail Kiosk @ Ground Zero","Van Riebeek Gardens, Heatherlands, George","R150",-33.9468783,22.4572772,"10 km forest hike."),
 ("84951","Monkey Swings 8 km Hike","2026-12-26","08:00-12:00","George","Trail Kiosk @ Ground Zero","Van Riebeek Gardens, Heatherlands, George","R150",-33.9468783,22.4572772,"8 km hike."),
]:
    add(title=_t,category="nature",start_date=_d,time=_tm,town=_town,venue=_ven,venue_address=_adr,price_from=_p,ticket_url=_EN+_id,source_url=_EN+_id,source_name="Entry Ninja",
        notes=_VB+_n,lat=_la,lng=_lo,geo_source="event page")
add(title="Jakhals MTB & Trail Run Challenge",category="funrun",start_date="2027-01-30",time="07:00",town="George",
    venue="ArendsRus Country Lodge",venue_address="Geelhoutboom, George",price_from="R50",ticket_url=_EN+"85008",source_url=_EN+"85008",source_name="Entry Ninja",
    notes="MTB and trail run on routes around Jonkersberg and Geelhoutboom, George (Jakhals Events). From R50 on Entry Ninja.",
    lat=-33.934456,lng=22.326404,geo_source="event page")
add(title="RaDiAte (live music, drum circle & DJs)",category="music",start_date="2027-02-06",time="16:30",town="Knysna",
    venue="The Node Knysna",venue_address="28 Main Road, Knysna",price_from="",ticket_url="https://www.quicket.co.za/events/404003-radiate/",
    source_url="https://www.quicket.co.za/events/404003-radiate/",source_name="Quicket",
    notes="Evening under the milkwood trees: cacao ceremony and drum circle, live bands (Davide Shamanzi, Cami Scoundrel, Siliolbe, Wiseman & Sons, Mamma Fire Key), then DJs. Date moved to 6 Feb 2027.")

# Featherbed Co. (Knysna): Nashville & Nukes evening, verified 19 Dec 2026 on Quicket and featherbed.co.za
add(title="Roan Ash / DJ Nukes",category="concert",start_date="2026-12-19",time="17:00 (check-in 16:30)",town="Knysna",
    venue="Featherbed Nature Reserve",venue_address="Boat departs Cruise Cafe, 1 Remembrance Avenue, Knysna",price_from="R750",ticket_url="https://www.quicket.co.za/events/409610-roan-ash-dj-nukes/",
    source_url="https://www.quicket.co.za/events/409610-roan-ash-dj-nukes/",source_name="Quicket",alt_sources=["https://www.featherbed.co.za/","https://www.quicket.co.za/organisers/99909-featherbed"],
    notes="Live music by Roan Ash, then DJ Nukes, at the reserve (boat access only). R750 per person includes the return Paddle Cruiser cruise and a burger, fish & chips or chicken prego roll. Boat leaves the Cruise Cafe at 17:00 sharp (check in 16:30). Return boats from Featherbed at 21:30 and 23:00 per Quicket (featherbed.co.za says 21:00 and 22:30; confirm when booking). Bookings: gm@featherbed.co.za or Quicket.")


# ---- Weekly refresh 21 Dec 2026 ----
_NVTCAL="https://calendar.google.com/calendar/embed?src=c_0c8eed51fe165d69df5a9ca70bb1f5d1d13a7e4c9f6d50aa19428ef35cdd6aba%40group.calendar.google.com&ctz=Africa%2FJohannesburg"
_NVT="https://nvt.org.za/"
# Visit Mossel Bay
add(title="Nag Mark @ Hart and Bosch Village (Christmas market)",category="market",start_date="2026-12-21",time="16:00-21:00",town="Hartenbos",
    venue="Hart & Bosch Village",venue_address="R102, Hartenbos",price_from="",ticket_url="",source_url="https://visitmosselbay.co.za/event/nag-mark-hart-and-bosch-village/",
    source_name="Visit Mossel Bay (tourism calendar)",notes="Christmas night market at Hart & Bosch Village: stalls and the Big White Tent gift market, snake handlers, merry-go-round, The PlayHaus, live music by Schwabie, food and drinks at Glenhoff Brauhaus. Everything stays open until 21:00.",
    lat=-34.1126,lng=22.1062,geo_source="parkrun event map")
add(title="Francois Bouwer @ iL Mazzo (Christmas Eve)",category="concert",start_date="2026-12-24",time="",town="Hartenbos",
    venue="iL Mazzo (Pizza e Vino), Hartenbos Seefront",venue_address="Hartenbos Seefront, Hartenbos",price_from="",ticket_url="",
    source_url="https://visitmosselbay.co.za/event/francois-bouwer-il-mazzo/",source_name="Visit Mossel Bay (tourism calendar)",
    notes="Live entertainment by Francois Bouwer at iL Mazzo Cocktail Bar on Christmas Eve. The listing's time (00:00-15:00) does not match its description of an evening of live entertainment, so the time is left blank; confirm with the venue (044 333 0203).",
    lat=-34.126826,lng=22.117948,geo_source="nominatim")
add(title="Klein-Brakrivier Beach Cleanup",category="community",start_date="2026-12-27",time="07:30",town="Klein Brak",
    venue="Klein-Brakrivier Beach",venue_address="Klein-Brakrivier Beach, Klein Brak",price_from="",ticket_url="",
    source_url="https://visitmosselbay.co.za/event/klein-brakrivier-beach-cleanup/",source_name="Visit Mossel Bay (tourism calendar)",
    notes="Community beach cleanup organised with the Junior Town Council and Midbrak Conservancy. Bags provided; bring a hat, sunscreen and comfortable clothing. Contact Rika, 076 903 7578.")
add(title="Dylan and Dave at iL Mazzo",category="concert",start_date="2027-01-01",time="17:00-20:00",town="Hartenbos",
    venue="iL Mazzo (Pizza e Vino), Hartenbos Seefront",venue_address="Hartenbos Seefront, Hartenbos",price_from="",ticket_url="",
    source_url="https://visitmosselbay.co.za/event/dylan-and-dave-at-il-mazzo/",source_name="Visit Mossel Bay (tourism calendar)",
    notes="New Year's Day live music with two performers, Dylan and Dave, at iL Mazzo Cocktail Bar, Hartenbos seefront.",
    lat=-34.126826,lng=22.117948,geo_source="nominatim")
# Visit George / toodoo
add(title="The Christmas Runaway Bride (festive walk & run)",category="community",start_date="2026-12-22",time="Gathering 19:00, run starts 20:00",town="George",
    venue="St Paul's Street, George",venue_address="St Paul's Street, George",price_from="Free",ticket_url="",
    source_url="https://visitgeorge.co.za/event/the-christmas-runaway-bride/",source_name="Visit George",
    alt_sources=["https://www.toodoo.co.za/the-christmas-runaway-bride-at-st-paul-street/"],
    _img="https://visitgeorge.co.za/wp-content/uploads/2026/12/933121276_1776440097825639_3572763687699806518_n.jpg",
    notes="Festive community walk and run, part of the Oewerstraat Christmas celebrations: dress in wedding attire. Route under 1 km from St Paul Street along Spruit Street to Oewer Street. No entry fee; donations to Borchards Paws.")
add(title="Pollocks at Wilderness Christmas Day (live music & festive dining)",category="festive",start_date="2026-12-25",time="Live music 11:30-14:30",town="Wilderness",
    venue="Pollocks at Wilderness, Milkwood Village",venue_address="Milkwood Village, Wilderness",price_from="",ticket_url="",
    source_url="https://visitgeorge.co.za/event/pollocks-at-wilderness-christmas-day/",source_name="Visit George",
    _img="https://visitgeorge.co.za/wp-content/uploads/2026/12/popop.jpg",
    notes="Christmas Day celebration at Pollocks, Milkwood Village, Wilderness, with live music by Christo from 11:30 to 14:30. The restaurant is open 09:00-23:00 with its normal menu; kitchen service 09:00-15:00. Bookings: 044 877 0481.",
    lat=-33.99406,lng=22.573537,geo_source="nominatim")
add(title="New Year's Eve at Vineam Castle (Great Gatsby dinner)",category="festive",start_date="2026-12-31",time="18:00-01:00",town="George",
    venue="Vineam Castle",venue_address="Vineam Castle, George",price_from="R1750 per adult",ticket_url="",
    source_url="https://www.toodoo.co.za/new-years-eve-at-vineam-castle/",source_name="toodoo.co.za",
    _img="https://www.toodoo.co.za/wp-content/uploads/2026/12/936735128_122162528907206744_3880194918280111658_n.jpg",
    notes="Adults-only Great Gatsby / Roaring Twenties New Year's Eve: welcome drink, 5-course dinner, DJ and live entertainment, a gift and a midnight celebration.")
# Visit Knysna
add(title="Portland Country Estate Art Exhibition",category="arts",start_date="2026-12-15",end_date="2027-01-05",time="10:00",town="Knysna",
    venue="Portland Manor",venue_address="Portland Manor, Rheenendal Road, Knysna",price_from="Free",ticket_url="",
    source_url="https://www.visitknysna.co.za/whats-on/events/portland-country-estate-art-exhibition/",source_name="Visit Knysna",
    _img="https://www.visitknysna.co.za/wp-content/uploads/2026/12/Portland-Country-Estate-Art-Exhibition.jpg",
    notes="Summer exhibition of works by 10 established artists at Portland Country Estate, with art workshops and family activities; on-site restaurant. Free entry, child-friendly. Portland Manor: 067 314 2127.",
    lat=-33.96127,lng=22.988745,geo_source="event page")
# Island Cafe Christmas Eve dinner (AllEvents, organised by Island Cafe Knysna)
add(title="Christmas Eve Dinner at Island Cafe (The Turbine Hotel & Spa)",category="festive",start_date="2026-12-24",time="18:30",town="Knysna",
    venue="Island Cafe, The Turbine Boutique Hotel & Spa",venue_address="The Turbine Boutique Hotel and Spa, Knysna",price_from="",ticket_url="",
    source_url="https://allevents.in/knysna/christmas-eve-dinner/200031005941754",source_name="AllEvents (Island Cafe Knysna)",
    _img="https://cdn-az.allevents.in/events5/banners/d028e07076162abcde996fdb403d96c6f0662b4036d0b7f7b0e8d5d488cff330-rimg-w1200-h1695-dc383868-gmir?v=1794182694",
    notes="Christmas Eve dinner: mezze plate, choice of starter and main course, and a Christmas dessert plate. Bookings essential, seating limited: 044 050 3500.",
    lat=-34.048821,lng=23.048836,geo_source="event page")
# Nature's Valley Trust (nvt.org.za and its public events calendar)
add(title="NVT Fynbos Flower Safari",category="nature",start_date="2026-12-21",time="08:00-10:00",town="Nature's Valley",
    venue="R102 Picnic Site (Salt River Trail)",venue_address="R102, Nature's Valley",price_from="",ticket_url="",
    source_url=_NVT,source_name="Nature's Valley Trust",alt_sources=[_NVTCAL],notes="Guided fynbos flower outing by the Nature's Valley Trust; meet at the R102 Picnic Site on the Salt River Trail.")
add(title="NVT Conservation Quiz Night (family teams)",category="quiz",start_date="2026-12-22",time="16:00-18:00",town="Nature's Valley",
    venue="Phyl Martin Park",venue_address="Phyl Martin Park, Nature's Valley",price_from="",ticket_url="",
    source_url=_NVT,source_name="Nature's Valley Trust",alt_sources=[_NVTCAL],notes="Conservation quiz night where family teams compete, hosted by the Nature's Valley Trust at Phyl Martin Park.",
    lat=-33.978848,lng=23.563098,geo_source="nominatim")
add(title="Christmas Carols @ Syndicate Lawn (Nature's Valley)",category="community",start_date="2026-12-23",time="20:00-21:00",town="Nature's Valley",
    venue="Syndicate Lawn",venue_address="Syndicate Lawn, Nature's Valley",price_from="",ticket_url="",
    source_url=_NVTCAL,source_name="Nature's Valley Trust events calendar",alt_sources=[_NVT],
    notes="Christmas carol gathering on the Syndicate Lawn, Nature's Valley, listed on the Nature's Valley Trust public events calendar (linked from nvt.org.za).",
    lat=-33.980798,lng=23.560717,geo_source="nominatim")
add(title="Father Christmas @ Syndicate Lawn (Nature's Valley)",category="community",start_date="2026-12-24",time="18:00-20:00",town="Nature's Valley",
    venue="Syndicate Lawn",venue_address="Syndicate Lawn, Nature's Valley",price_from="",ticket_url="",
    source_url=_NVTCAL,source_name="Nature's Valley Trust events calendar",alt_sources=[_NVT],
    notes="Father Christmas visit on the Syndicate Lawn, Nature's Valley, on Christmas Eve, listed on the Nature's Valley Trust public events calendar (linked from nvt.org.za).",
    lat=-33.980798,lng=23.560717,geo_source="nominatim")
# Venture Butik guided hikes (Entry Ninja)
_VB="Guided outing by Venture Butik (Entry Ninja). "
add(title="Tierkop Hut & Cave Expedition (guided hike, 12.5 km)",category="nature",start_date="2026-12-29",time="08:00 (meet 07:45)",town="George",
    venue="Tolbos Building, Saasveld Campus, Nelson Mandela University",venue_address="Saasveld, George",price_from="R150",ticket_url=_EN+"85040-tierkop-cave",source_url=_EN+"85040-tierkop-cave",source_name="Entry Ninja",
    notes=_VB+"Family hiking holiday club: about 12.5 km in the Saasveld mountains to the Tierkop hut and cave, starting and finishing at the Tolbos building, Saasveld. Entry Ninja lists the venue as Madiba Drive, George.",
    lat=-33.968305,lng=22.493237,geo_source="event page",_img="https://d1zwi51l39apzt.cloudfront.net/uploads/event-image/85040/103373/conversions/746734-card.png")
add(title="Camferskloof Neck Hike (guided hike, 5.5 km)",category="nature",start_date="2026-12-30",time="08:00 (meet 07:45)",town="George",
    venue="Sputnik, Camferskloof Neck, Outeniqua Pass",venue_address="Camferskloof Neck, Outeniqua Pass, George",price_from="R150",ticket_url=_EN+"85052-camferskloof",source_url=_EN+"85052-camferskloof",source_name="Entry Ninja",
    notes=_VB+"5.5 km hike through the Camferskloof mountains and ravines, about 5 km up the Outeniqua Pass; estimated 3.5-4 hours, 355 m elevation gain.",
    lat=-33.881466,lng=22.399369,geo_source="event page",_img="https://d1zwi51l39apzt.cloudfront.net/uploads/event-image/80992/103355/conversions/744389-card.png")
add(title="Arch Dam 5 km Hike, Swim & Picnic",category="nature",start_date="2026-12-31",time="08:00 (meet from 07:45)",town="George",
    venue="Trail Kiosk @ Ground Zero",venue_address="Van Riebeek Gardens, Heatherlands, George",price_from="R100",ticket_url=_EN+"85056-arch-dam",source_url=_EN+"85056-arch-dam",source_name="Entry Ninja",
    notes=_VB+"5 km hike up to the historic Westkloof Arch Dam (built 1925, George's first modern reservoir) below the railway tunnel, with a swim and picnic at the dam.",
    lat=-33.946878,lng=22.457277,geo_source="event page",_img="https://d1zwi51l39apzt.cloudfront.net/uploads/event-image/85056/103380/conversions/746893-card.png")
add(title="Knysna Bull 2027 (3-day MTB stage race, 200 km)",category="sport",start_date="2027-05-06",end_date="2027-05-08",time="",town="Knysna",
    venue="Knysna Waterfront",venue_address="21 Waterfront Dr, Knysna Central, Knysna, 6570",price_from="",ticket_url=_EN+"85053-knysna-bull",source_url=_EN+"85053-knysna-bull",source_name="Entry Ninja",
    notes="Three-day, 200 km mountain-bike stage race through Knysna's forest, plantations and coastal ridges, every stage finishing at the Knysna Waterfront: Stage 1 Patriarch 70 km, Stage 2 Matriarch 70 km, Stage 3 Calf 60 km. Solo, team of 2 and e-bike entries; field limited to 300 riders. Organised by Eleveight Experiences and Events. Entry Ninja showed online entries as closed when checked on 21 Dec 2026.",
    lat=-34.040623,lng=23.04503,geo_source="event page")
# Howler: WLDR trail run
add(title="Stinkhoutkloof trail run 2027",category="funrun",start_date="2027-01-30",time="Check-in 07:15, start 08:00",town="Nature's Valley",
    venue="Covie Church, Nature's Valley",venue_address="Covie, Nature's Valley",price_from="R480",ticket_url="https://wldr.howler.co.za/stinkhoutkloof2027",source_url="https://wldr.howler.co.za/stinkhoutkloof2027",source_name="Howler",
    notes="WLDR forest trail run near Nature's Valley and Covie, starting and finishing at the Covie Church. Ages 16 and older; parking at the start/finish.",
    _img="https://d1as2iufift1z3.cloudfront.net/rails/active_storage/blobs/proxy/eyJfcmFpbHMiOnsiZGF0YSI6MjM5NDk1LCJwdXIiOiJibG9iX2lkIn19--8a1e6412f1b868931b87b08cc3426e42af422d35/Stinkhoutkloof%202027%20%231.JPG")
# Quicket listing whose venue field points to the wrong beach: Grease at Hobie Beach, Plett
add(title="Movies At The Beach presents Grease @ Hobie Beach, Plettenberg Bay",category="film",start_date="2027-01-09",time="20:00 (doors 18:30)",town="Plettenberg Bay",
    venue="Hobie Beach",venue_address="Meeding Street, Hobie Beach, Plettenberg Bay",price_from="R100",ticket_url="https://www.quicket.co.za/events/413188-movies-at-the-beach-presents-grease-hobie-beach-pletteneberg-bay/#tickets",
    source_url="https://www.quicket.co.za/events/413188-movies-at-the-beach-presents-grease-hobie-beach-pletteneberg-bay/",source_name="Quicket",
    notes="Movies at the Beach: outdoor screening of Grease on Hobie Beach, Plettenberg Bay, Saturday 9 January 2027 (Open Plan Pictures). General admission R100 (R120 at the door), VIP R350. Quicket's venue field says Santos Beach, Mossel Bay, but the title, description and event details say Hobie Beach, Plettenberg Bay.",
    lat=-34.05696,lng=23.378124,geo_source="event page",
    _img="https://images.quicket.co.za/1039235_0.jpeg")
# My Stilbaai
add(title="Jo Black LIVE @ Barefoot Market",category="concert",start_date="2026-12-21",time="18:30",town="Still Bay",
    venue="Barefoot Market Stilbaai",venue_address="GK & Waterblom Drive, along the Goukou River, Stilbaai West",price_from="R250 (kids R120)",ticket_url="",
    source_url="https://mystilbaai.co.za/events/",source_name="My Stilbaai events",notes="Jo Black live at the Barefoot Market, Stilbaai West. Tickets: 082 971 6507.",
    lat=-34.344196,lng=21.38359,geo_source="venue (as other Barefoot Market listings)")

# ---- Weekly venue watch 21 Dec 2026 ----
_WC=dict(town="Wilderness",venue="266 Taaibos Rd, Hoekwil",venue_address="266 Taaibos Rd, Hoekwil, Wilderness, 6560",price_from="R450",source_name="Quicket",alt_sources=["https://www.toodoo.co.za/woodcarving-workshop-in-wilderness/"])
add(title="Woodcarving workshop in Wilderness (December #2)",category="arts",start_date="2026-12-27",time="09:00-13:00",
    ticket_url="https://www.quicket.co.za/events/404318-woodcarving-workshop-in-wilderness-december-2/#tickets",
    source_url="https://www.quicket.co.za/events/404318-woodcarving-workshop-in-wilderness-december-2/",
    notes="Barefoot Carpenter hand-tool woodcarving and whittling workshop: fundamentals of grain and tools, then free-form carving with heirloom and hand-forged tools. Physically exerting; not for under-10s.",**_WC)
add(title="Woodcarving workshop in Wilderness (January)",category="arts",start_date="2027-01-04",time="09:00-13:00",
    ticket_url="https://www.quicket.co.za/events/412417-woodcarving-workshop-in-wilderness-january/#tickets",
    source_url="https://www.quicket.co.za/events/412417-woodcarving-workshop-in-wilderness-january/",
    notes="Barefoot Carpenter hand-tool woodcarving and whittling workshop: fundamentals of grain and tools, then free-form carving with heirloom and hand-forged tools. Physically exerting; not for under-10s.",**_WC)
add(title="Garden Route Junior Bush Camp at Groenvlei",category="nature",start_date="2027-01-03",end_date="2027-01-04",occurrences=["2027-01-03","2027-01-04"],time="",
    town="Sedgefield",venue="Groenvlei",venue_address="Groenvlei, Sedgefield",price_from="R500 per child (day camp); R1,500 overnight",
    ticket_url="https://garden-route-junior-adventure-camps.base44.app/select-camp",source_url="https://www.toodoo.co.za/garden-route-junior-bush-camp-at-groenvlei/",source_name="toodoo",alt_sources=[],
    notes="Screen-free bush adventure for children aged 8 to 13 in the Goukamma Nature Reserve buffer zone near Sedgefield: canoeing, hiking, fishing, archery, animal husbandry, bushcraft and survival skills. toodoo lists Sun 3 Jan 2027 (day camp, R500) and Mon 4 Jan 2027 (overnight, R1,500). Organiser Sasha, 066 299 5087.")
add(title="Rocks, Docks and Hollyhocks – Three-Day Watercolour Workshop",category="arts",start_date="2027-01-22",end_date="2027-01-24",time="09:00",
    town="Sedgefield",venue="Zanne's Small Studio",venue_address="Zanne's Small Studio, Sedgefield",price_from="R4,050",
    ticket_url="",source_url="https://www.toodoo.co.za/rocks-docks-and-hollyhocks-three-day-watercolour-workshop/",source_name="toodoo",alt_sources=[],
    notes="Three-day watercolour workshop with Grant Wood, facilitated by Zanne Small at her Small Studio in Sedgefield, 22-24 January 2027: coastal landscapes, boats, reflections and flowers. Beginners and enthusiasts; all art materials and lunch included. Bookings: 082 775 1104.")
add(title="The Honeymooners Live at Field & Vine, Uniondale",category="concert",start_date="2026-12-30",time="13:00",
    town="George",venue="Field & Vine, Uniondale",venue_address="56 Voortrekker Rd, Uniondale",price_from="Free entry",
    ticket_url="",source_url="https://stayhappening.com/e/the-honeymooners-live-at-field-andamp-vine-uniondale-wed-30-dec-E2IT078RSEB",source_name="StayHappening (The Honeymooners Band)",alt_sources=[],
    notes="Poolside party, lunch and hoedown with The Honeymooners from 13:00 on Wednesday 30 December 2026 at Field & Vine, Uniondale (George municipal area). Free entry; bookings essential on +27 64 687 3983. Burger specials.")
add(title="NYE Party – The Honeymooners Live at Rosie's Steak Bar, Sedgefield",category="concert",start_date="2026-12-31",time="18:00",
    town="Sedgefield",venue="Rosie's Steak Bar",venue_address="N2, Pinelake, Sedgelinks, Sedgefield",price_from="R140",
    ticket_url="",source_url="https://stayhappening.com/e/nye-party-the-honeymooners-live-at-rosies-steak-bar-sedgefield-thurs-31-dec-E2IT08T8I7N",source_name="StayHappening (The Honeymooners Band)",alt_sources=[],
    notes="New Year's Eve party at Rosie's Steak Bar from 18:00: Davey Mac 18:00-20:00, The Honeymooners 20:00-22:00, DJ East from 22:00. R140; tickets from the venue, +27 64 651 6517.",nye=True)
_GOU=dict(town="Mossel Bay",venue="Gourikwa Nature Reserve",venue_address="Gourikwa Nature Reserve, Mossel Bay",price_from="R150",ticket_url="",source_name="Visit Mossel Bay (tourism calendar)",alt_sources=[])
add(title="Tibetan Singing Bowls at Gourikwa Nature Reserve",category="community",start_date="2026-12-21",end_date="2026-12-30",occurrences=["2026-12-21","2026-12-30"],time="17:00-19:00",
    source_url="https://visitmosselbay.co.za/event/tibetan-singing-bowls/",
    notes="Nepalese singing-bowl vibrational sound journey at Gourikwa Nature Reserve, Mon 21 Dec and Wed 30 Dec 2026, 17:00-19:00. R150; bookings close 19 and 28 December respectively. Bring a drink for the boma fire afterwards. Contact +27 87 702 9126.",**_GOU)
_UMH=dict(town="Mossel Bay",venue="Umhlaba Pottery",venue_address="11 Kloof Street, Mossel Bay",time="10:00-13:00",ticket_url="https://umhlabapottery.co.za/",source_name="Visit Mossel Bay (tourism calendar)",alt_sources=[])
add(title="Ceramic Platters pottery workshop at Umhlaba Pottery",category="arts",start_date="2026-12-22",price_from="R450",
    source_url="https://visitmosselbay.co.za/event/ceramic-platters/",
    notes="Handbuilding workshop: make your own ceramic platter, with botanical impressions or your own textures. Beginners welcome; glazed and fired for later collection. Booking essential.",**_UMH)
add(title="French Butter Bell pottery workshop at Umhlaba Pottery",category="arts",start_date="2026-12-30",price_from="R375",
    source_url="https://visitmosselbay.co.za/event/french-butter-bell-pottery-workshop/",
    notes="Handbuilding workshop: make a traditional French butter bell (water base and bell lid) that keeps butter fresh without the fridge. Beginners welcome. Booking essential.",**_UMH)
add(title="Weave your ceramic basket workshop at Umhlaba Pottery",category="arts",start_date="2027-01-06",price_from="R450",
    source_url="https://visitmosselbay.co.za/event/weave-your-ceramic-basket-workshop/",
    notes="Handbuilding workshop: weave a ceramic basket from clay strips. Beginners welcome; glazed and fired for later collection. Booking essential.",**_UMH)
add(title="iNaturalist Great Southern Bioblitz (Knysna)",category="nature",start_date="2026-12-28",time="08:00-16:00",
    town="Knysna",venue="Knysna High School Hostel",venue_address="Knysna High School Hostel, Knysna",price_from="R120",
    ticket_url="",source_url="https://www.visitknysna.co.za/whats-on/events/inaturalist-great-southern-bioblitz/",source_name="Visit Knysna",alt_sources=[],
    notes="7th iNaturalist Great Southern Bioblitz, recording wildlife observations around Knysna. Organised by Pledge Nature Reserve; contact +27 82 773 4118.")
add(title="Body Awake Nia & TRE Pop-up",category="community",start_date="2026-12-31",time="07:00-09:00",
    town="Knysna",venue="Holy Trinity Church Hall, Belvidere",venue_address="Holy Trinity Church Hall, Belvidere, Knysna",price_from="R380",
    ticket_url="",source_url="https://www.visitknysna.co.za/whats-on/events/body-awake-nia-tre-pop-up/",source_name="Visit Knysna",alt_sources=[],
    notes="Close out the year with a morning of Nia followed by TRE (tension release exercises), 31 December 2026. Bookings via WhatsApp, +27 79 318 4025 (Cecile); limited spots.")
add(title="Funfair @ Hart and Bosch Village",category="festive",start_date="2026-12-18",end_date="2027-01-03",time="10:00-20:00",
    town="Hartenbos",venue="Hart & Bosch Village",venue_address="R102, Hartenbos, 6500",price_from="",
    ticket_url="",source_url="https://visitmosselbay.co.za/event/funfair-hart-and-bosch-village/",source_name="Visit Mossel Bay (tourism calendar)",alt_sources=[],
    notes="Fun4u Fun Fair at Hart & Bosch Village over the festive holidays, 18 December 2026 to 3 January 2027, 10:00-20:00. Contact 081 444 3410.")
add(title="Gin in the Garden – Cape Saint Blaize gin tastings",category="festive",start_date="2026-12-14",end_date="2027-01-08",time="10:00-17:00",recurrence="Daily walk-in tastings, 14 Dec 2026 - 8 Jan 2027, 10:00-17:00",
    town="Mossel Bay",venue="Cape Saint Blaize Gin Distillery (Cafe Gannet)",venue_address="1 Market Street, Mossel Bay, 6500",price_from="",
    ticket_url="",source_url="https://visitmosselbay.co.za/event/gin-in-the-garden/",source_name="Visit Mossel Bay (tourism calendar)",alt_sources=[],
    notes="Walk-in gin tasting experience hosted by Cape Saint Blaize Gin Distillery: tutored tastings and sushi, chocolate and food pairings. No bookings required; enter via Market Street at the gin distillery.")
add(title="Tortoise Tuff 2027 (30 km, 21 km, 10 km & 3 km)",category="funrun",start_date="2027-03-20",time="06:45",
    town="Sedgefield",venue="Sedgefield Primary School",venue_address="Sedgefield Primary School, Sedgefield",price_from="",
    ticket_url="",source_url="https://runningcalendar.co.za/events/tortoise-tuff/2027",source_name="RunningCalendar",alt_sources=[],
    notes="Sedgefield Striders' annual Tortoise Tuff road race, Saturday 20 March 2027 from 06:45 at Sedgefield Primary School: 30 km, 21 km, 10 km and 3 km.",
    lat=-34.018987,lng=22.808892,geo_source="event page")
