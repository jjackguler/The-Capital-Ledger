// City of Ottawa road events, Environment Canada weather: both saved December 26, 2026 at 12:01 p.m.
// Shown only when the live feeds cannot be reached.
const SNAPSHOT={at:'2026-12-26T12:01',
weather:{temp:4,sky:'cloudy',wind:26,gust:42,warn:[],alerts:[],next:[
['Today','Cloudy. Wind southwest 30 km/h gusting to 50. High plus 4.'],
['Tonight','Partly cloudy. Wind southwest 20 km/h gusting to 40 becoming light late this evening. Low minus 1. Wind chill minus 5 overnight.'],
['Sunday','A mix of sun and cloud. Wind up to 15 km/h. High plus 4. Wind chill minus 3 in the morning.']]},
events:[
[26371,'CONSTRUCTION','Bank lane reductions in both directions between Riverside westbound and Collins due to construction. Cyclists and pedestrians not affected. From March 25 to December 2026.','MEDIUM','2026-03-25T07:00','2026-12-31T17:00',-75.6668,45.3772],
[26600,'CONSTRUCTION','417 W/B off ramp at Bayshore left-turn lane to Richmond closed off-peak due to construction, from April 29th to December 31. Cyclists and pedestrians not affected.','MEDIUM','2026-04-29T06:00','2026-12-31T17:00',-75.8032,45.3479],
[26792,'CONSTRUCTION','Longpré closed between des Pères Blancs and Marier due to construction, May 18th to December 30th . Access for local traffic maintained.','LOW','2026-05-18T07:00','2026-12-30T17:00',-75.6642,45.4395],
[28171,'CONSTRUCTION','Place Hintonburg Place reduced to 1 lane with alternating traffic between Bayswater and dead end due to construction. Flagpersons present. From 7:00am, 09/08/26 to 5:00pm, 31/12/26','MEDIUM','2026-08-09T07:00','2026-12-31T17:00',-75.7212,45.4074],
[28321,'CONSTRUCTION','Hazeldean eastbound reduced to 1 lane between Kincardine and Edgewater due to construction.','MEDIUM','','',-75.8974,45.2923],
[28695,'CONSTRUCTION','Bank - periodic lane reductions in each direction between Leitrim and Blais/Miikana due to construction. Flagpersons present. Until December 31.','HIGH','2026-09-03T18:20','2026-12-31T21:00',-75.5997,45.3309],
[28705,'CONSTRUCTION','Booth - off-peak lane reduction between Fleet and Chaudiere Crossing. Flagpersons present. From 7:40am, 04/09/26 to 7:00pm, 31/03/27','HIGH','2026-09-04T07:40','2027-03-31T19:00',-75.7147,45.4161],
[28725,'CONSTRUCTION','Laurier and Elgin intermittent lane reductions in all directions due to construction. Expect delays. Until December 31.','UNKNOWN','2026-09-04T17:00','2026-12-31T19:00',-75.6929,45.4211],
[28777,'CONSTRUCTION','Albert and Lyon off-peak lane reductions at the intersection due to construction.','MEDIUM','','',-75.7044,45.4182],
[28863,'CONSTRUCTION','Bank northbound right lane closed between Strathcona and Isabella due to construction.','MEDIUM','','',-75.6908,45.4073],
[28901,'CONSTRUCTION','ST-LAURENT, BOUL southbound periodic bus lane closure between SMYTH / RUSSELL / LANCASTER and BOURASSA due to construction, from October 5th to June 4th, 2027.','MEDIUM','2026-10-02T07:00','2027-06-04T17:00',null,null],
[28904,'CONSTRUCTION','ST-LAURENT, BOUL southbound periodic bus lane closure between BOURASSA and SMYTH / RUSSELL / LANCASTER due to construction, from October 5th to June 4th, 2027. ','MEDIUM','2026-10-02T07:00','2027-06-04T17:00',-75.6258,45.4038],
[29459,'CONSTRUCTION','Riverside northbound right lane closed at Uplands due to construction. Expect delays.','HIGH','','',-75.691,45.3421],
[29798,'CONSTRUCTION','Lett lane reductions between Lloyd and Fleet due to construction, from October 28th to January 25th.','LOW','2026-10-28T00:00','2027-01-25T00:00',-75.7128,45.415],
[29799,'CONSTRUCTION','ALBERT lane reduction between ELGIN and METCALFE due to construction, from October 29th to January 26th.','MEDIUM','2026-10-29T00:00','2027-01-26T17:00',-75.6943,45.4225],
[29845,'SPECIAL_EVENT','GEORGE eastbound lane reduction between SUSSEX and BY WARD MARKET sq due to a special event, from October 29th to January 27th.','MEDIUM','2026-10-29T00:00','2027-01-27T17:00',-75.694,45.4263],
[30401,'CONSTRUCTION','(LRT) Byron westbound closed between Compton and Richardson due to construction, until August 31st, 2027. Avoid area.','HIGH','2026-12-09T06:00','2027-09-01T00:00',-75.7756,45.3765],
[30405,'CONSTRUCTION','(LRT) BYRON closed between WOODROFFE and REDWOOD due to construction, from December 8th 11:00pm to August 31st, 2027, 11:59pm','HIGH','2026-12-07T06:00','2027-09-01T00:00',-75.7749,45.3772],
[30425,'CONSTRUCTION','(LRT) BYRON closed between COMPTON and WOODROFFE due to construction. From December 8th 2026, to August 31st 2027.','MEDIUM','2026-12-08T07:00','2027-08-31T17:00',-75.7755,45.3766],
[30623,'CONSTRUCTION','Highway 417 Eastbound from ELGIN ST to MAIN ST - Nightly Engineering Investigation. 1 Left Lane(s). Left lane closure affecting EB/WB traffic.(Ottawa). 2027-01-04 21:00 to 2027-01-08 06:00','UNKNOWN','2027-01-04T21:00','2027-01-08T06:00',-75.685,45.4118],
[30423, "CONSTRUCTION", "BAYSWATER closed between GLADSTONE and YOUNG due to construction. From December 29th to 30th.", "MEDIUM", "2026-12-25T07:00", "2026-12-30T17:00", -75.7182, 45.4026],
[30651, "INCIDENT", "Innes westbound lane reductions at Wildflower/ Noëlla Leclair due to a collision.", "MEDIUM", "", "", -75.501, 45.4568],
[30652, "CONSTRUCTION", "Highway 417 Eastbound from Highway 7 to WALKLEY RD - Nightly Maintenance. 1 Alternating Lane. Detailed closure information is as follows: Mon-Wed: 10:00-06:00 Nearby ramps may be affected. 2026-12-28 10:00 to 2026-12-31 06:00", "UNKNOWN", "2026-12-28T10:00", "2026-12-31T06:00", -75.9644, 45.277],
[30653, "CONSTRUCTION", "Highway 417 Eastbound from Highway 7 to WALKLEY RD - Nightly Maintenance. 1 Alternating Lane. Various ON / OFF ramps EB & WB to be closed for short durations as needed. 2026-12-28 10:00 to 2026-12-31 06:00", "UNKNOWN", "2026-12-28T10:00", "2026-12-31T06:00", -75.9644, 45.277],
[30654, "CONSTRUCTION", "Highway 417 Eastbound from Highway 7 to CAMPBELL DR - Nightly Moving Maintenance Closure. 1 Alternating Lane. Various ON / OFF ramps will be closed for short periods, for work to be completed. 2026-12-28 09:00 to 2026-12-31 06:00", "UNKNOWN", "2026-12-28T09:00", "2026-12-31T06:00", -75.9644, 45.277],
[30655, "CONSTRUCTION", "Highway 417 Eastbound from WHITE LAKE RD (IC184)/CR 2 (Antrim Truck Stop) to OTTAWA RD 29 - Continuous Maintenance. 1 Alternating Lane. Alternating left and right lane closures affecting EB/WB traffic.(Arnprior) Detailed closure information is as follows: All days: 21:00-06:00. 2026-12-28 21:00 to 2026-12-29 06:00", "UNKNOWN", "2026-12-28T21:00", "2026-12-29T06:00", -76.3728, 45.4209],
[30656, "CONSTRUCTION", "Highway 417 Eastbound from Highway 7 to Highway 416 - Nightly Maintenance. 1 Alternating Lane. Alternating left and right lane closures 417 EB/WB.(Kanata) Detailed closure information is as follows: All days: 10:00-06:00. 2026-12-28 10:00 to 2026-12-30 06:00", "UNKNOWN", "2026-12-28T10:00", "2026-12-30T06:00", -75.9644, 45.277]
]};

// The city's news feed as saved with the rest: date, desk, the city's title, the end of its address.
SNAPSHOT.city=[
['2026-12-21','weather','Expect the unexpected: Eight ways to prepare for extreme winter weather','expect-unexpected-eight-ways-prepare-extreme-winter-weather'],
['2026-12-18','community','Ottawa’s generosity shines at 42nd OC Transpo / Loblaw Annual Holiday Food Drive','ottawas-generosity-shines-42nd-oc-transpo-loblaw-annual-holiday-food-drive'],
['2026-12-17','arts','Discover local sounds on the 2026 #ottmusic Winter City Sounds Playlist','discover-local-sounds-2026-ottmusic-winter-city-sounds-playlist'],
['2026-12-17','cityhall','Holiday season schedule changes','holiday-season-schedule-changes-0'],
['2026-12-16','roads','OC Transpo winter service improvements begin Sunday, December 20','oc-transpo-winter-service-improvements-begin-sunday-december-20'],
['2026-12-16','safety','Protect yourself from job posting scams','protect-yourself-job-posting-scams'],
['2026-12-15','safety','Don’t let a holiday fire set your festivities ablaze','dont-let-holiday-fire-set-your-festivities-ablaze'],
['2026-12-14','cityhall','Be it resolved that you join this board or committee','be-it-resolved-you-join-board-or-committee'],
['2026-12-13','cityhall','City of Ottawa lowers flags to half-mast in honour of former Prime Minister Paul Martin','city-ottawa-lowers-flags-half-mast-honour-former-prime-minister-paul-martin'],
['2026-12-11','community','City outlines winter services response for people experiencing homelessness','city-outlines-winter-services-response-people-experiencing-homelessness']];

// The National Capital Commission's news page, saved the same day. The last field marks a safety notice.
SNAPSHOT.ncc=[
['2026-12-23','safety','Do not go onto the Rideau Canal ice surface','do-not-go-onto-the-rideau-canal-ice-surface',1],
['2026-11-20','cityhall','Season 13 of the NCC Urbanism Lab launches on November 25','season-13-of-the-ncc-urbanism-lab-launches-on-november-25-2']];

// Federal departments, saved the same day: date, desk, title, address.
SNAPSHOT.federal=[
['2026-12-18','safety','Government of Canada launches first national strategy to prevent and eliminate tuberculosis','https://www.canada.ca/en/public-health/news/2026/12/government-of-canada-launches-first-national-strategy-to-prevent-and-eliminate-tuberculosis.html'],
['2026-12-16','cityhall','Quarterly rent statistics, third quarter 2026','https://www.statcan.gc.ca/daily-quotidien/261216/dq261216c-eng.htm'],
['2026-12-14','cityhall','Consumer Price Index, November 2026','https://www.statcan.gc.ca/daily-quotidien/261214/dq261214a-eng.htm']];
