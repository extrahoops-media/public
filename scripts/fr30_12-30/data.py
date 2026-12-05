# Les 30 franchises 12/30 → 30/30 : contenu (source unique pour build.py)
# Chaque fait : kicker (petit), title (géant), tag (pastille), say (voix), en (ligne anglaise)


def F(kicker, title, tag, say, en=""):
    return {"kicker": kicker, "title": title, "tag": tag, "say": say, "en": en}


def P(name, years, facts):
    return {"name": name, "years": years, "facts": facts}


EPISODES = [
 dict(n=12, slug="fr30_12-heat", team="Heat", team_full="Miami Heat", de="du Heat", hashtag="miamiheat",
      publish="2026-12-07 21:00",
      teaser="Champion. MVP des finales. À 24 ans.",
      cands=[
       P("Alonzo Mourning", "1995 – 2002, 2005 – 2008", [
         F("1999 · 2000", "DÉFENSEUR DE L'ANNÉE", "2 fois", "Deux fois défenseur de l'année, en 1999 et en 2000.", "2x Defensive Player of the Year"),
         F("2006", "CHAMPION", "après une greffe de rein", "Et en 2006, après une greffe de rein, il revient et gagne le titre.", "Champion after a kidney transplant")]),
       P("LeBron James", "2010 – 2014", [
         F("4 SAISONS", "4 FINALES", "2 titres", "Quatre saisons à Miami. Quatre finales. Deux titres.", "4 seasons, 4 Finals, 2 titles"),
         F("2012 · 2013", "MVP", "+ MVP des finales", "MVP et MVP des finales, en 2012 et en 2013.", "MVP + Finals MVP, twice")]),
       P("Dwyane Wade", "2003 – 2016, 2018 – 2019", [
         F("2006", "MVP DES FINALES", "à 24 ans", "En 2006, il porte Miami vers son premier titre. MVP des finales.", "Finals MVP, first title in team history"),
         F("3", "TITRES", "2006 · 2012 · 2013", "Trois titres au total, tous avec le Heat.", "3 rings"),
         F("N°1", "MARQUEUR DU CLUB", "de tous les temps", "Et le meilleur marqueur de l'histoire du club.", "Franchise all-time leading scorer")]),
      ],
      sources=['https://www.basketball-reference.com/teams/MIA/leaders_career.html', 'https://www.nba.com/heat/history']),

 dict(n=13, slug="fr30_13-suns", team="Suns", team_full="Phoenix Suns", de="des Suns", hashtag="phoenixsuns",
      publish="2026-12-08 21:00",
      teaser="Deux MVP de suite. Pour un meneur d'1 mètre 91.",
      cands=[
       P("Charles Barkley", "1992 – 1996", [
         F("1993", "MVP", "première saison à Phoenix", "En 1993, pour sa première saison à Phoenix, il est MVP.", "MVP in his first season in Phoenix"),
         F("1993", "LA FINALE", "contre les Bulls de Jordan", "Et il emmène les Suns en finale, contre les Bulls de Jordan.", "Led Phoenix to the 1993 Finals")]),
       P("Devin Booker", "2015 – ...", [
         F("2017", "70 POINTS", "à 20 ans", "En 2017, à 20 ans, il met 70 points aux Celtics.", "70 points at age 20"),
         F("N°1", "MARQUEUR DU CLUB", "de tous les temps", "Aujourd'hui, c'est le meilleur marqueur de l'histoire des Suns.", "Franchise all-time leading scorer")]),
       P("Steve Nash", "1996 – 1998, 2004 – 2012", [
         F("2005 · 2006", "MVP", "2 fois de suite", "MVP en 2005. Et encore MVP en 2006.", "Back-to-back MVP"),
         F("5 FOIS", "MEILLEUR PASSEUR", "de la ligue", "Cinq fois meilleur passeur de la ligue avec Phoenix.", "5 assist titles in Phoenix"),
         F("1,91 M", "DOUBLE MVP", "", "Un meneur d'1 mètre 91, double MVP. Ça, c'est Nash.", "")]),
      ],
      sources=['https://www.nba.com/news/devin-booker-overtakes-walter-davis-becomes-suns-franchise-leader-in-points', 'https://www.nba.com/news/kia-nba-most-valuable-player-award-winners-phoenix-suns', 'https://www.basketball-reference.com/players/n/nashst01.html']),

 dict(n=14, slug="fr30_14-76ers", team="76ers", team_full="Philadelphia 76ers", de="des Sixers", hashtag="sixers",
      publish="2026-12-09 21:00",
      teaser="All-Star à chacune de ses saisons NBA.",
      cands=[
       P("Allen Iverson", "1996 – 2006, 2009 – 2010", [
         F("2001", "MVP", "1,83 m", "En 2001, avec 1 mètre 83, il est MVP. Le plus petit de l'histoire.", "Shortest MVP ever"),
         F("4 FOIS", "MEILLEUR MARQUEUR", "de la ligue", "Quatre titres de meilleur marqueur.", "4 scoring titles")]),
       P("Wilt Chamberlain", "1965 – 1968", [
         F("1966 · 1967 · 1968", "MVP", "3 fois de suite", "Trois MVP de suite avec Philadelphie.", "3 straight MVPs"),
         F("1967", "CHAMPION", "68 victoires", "Et le titre en 1967, avec 68 victoires en saison.", "1967 champion, 68 wins")]),
       P("Julius Erving", "1976 – 1987", [
         F("1981", "MVP", "", "Docteur J. MVP en 1981.", "1981 MVP"),
         F("1983", "CHAMPION", "", "Champion en 1983.", "1983 champion"),
         F("11 SAISONS", "11 FOIS ALL-STAR", "", "Onze saisons à Philadelphie. Onze fois All-Star.", "11 seasons, 11 All-Star games")]),
      ],
      sources=['https://www.nba.com/news/legendary-moments-history-allen-iverson-wins-mvp-2001-season', 'https://www.basketball-reference.com/players/e/ervinju01.html', 'https://www.basketball-reference.com/teams/PHI/1967.html']),

 dict(n=15, slug="fr30_15-jazz", team="Jazz", team_full="Utah Jazz", de="du Jazz", hashtag="utahjazz",
      publish="2026-12-10 21:00",
      teaser="Plus de 36 000 points. Presque tous avec le même maillot.",
      cands=[
       P("Rudy Gobert", "2013 – 2022", [
         F("2018 · 2019 · 2021", "DÉFENSEUR DE L'ANNÉE", "avec Utah", "Trois fois défenseur de l'année avec Utah.", "3x Defensive Player of the Year"),
         F("3", "FOIS ALL-STAR", "", "Et trois fois All-Star.", "3x All-Star")]),
       P("John Stockton", "1984 – 2003", [
         F("19 SAISONS", "UN SEUL CLUB", "", "Dix-neuf saisons. Un seul club.", "19 seasons, one team"),
         F("15 806", "PASSES", "record NBA", "Recordman de l'histoire aux passes. Et aux interceptions.", "All-time leader in assists and steals")]),
       P("Karl Malone", "1985 – 2003", [
         F("1997 · 1999", "MVP", "2 fois", "Deux fois MVP, en 1997 et 1999.", "2x MVP"),
         F("36 928", "POINTS", "en carrière", "36 928 points en carrière. Presque tous à Utah.", "36,928 career points"),
         F("1997 · 1998", "2 FINALES", "", "Et deux finales avec Stockton.", "2 Finals with Stockton")]),
      ],
      sources=['https://www.basketball-reference.com/players/m/malonka01.html', 'https://www.basketball-reference.com/leaders/ast_career.html', 'https://www.basketball-reference.com/players/g/goberru01.html']),

 dict(n=16, slug="fr30_16-cavaliers", team="Cavaliers", team_full="Cleveland Cavaliers", de="des Cavs", hashtag="cavs",
      publish="2026-12-11 21:00",
      teaser="Mené 3 à 1 en finale. Personne n'était jamais revenu.",
      cands=[
       P("Mark Price", "1986 – 1995", [
         F("4 FOIS", "ALL-STAR", "", "Quatre fois All-Star.", "4x All-Star"),
         F("1993 · 1994", "CONCOURS À 3 PTS", "2 victoires", "Et deux fois vainqueur du concours à 3 points.", "2x Three-Point Contest winner")]),
       P("Kyrie Irving", "2011 – 2017", [
         F("2012", "ROOKIE DE L'ANNÉE", "", "Rookie de l'année en 2012.", "2012 Rookie of the Year"),
         F("2016", "LE SHOOT", "match 7", "Et en 2016, le shoot à 3 points du match 7 de la finale.", "The Game 7 three")]),
       P("LeBron James", "2003 – 2010, 2014 – 2018", [
         F("2009 · 2010", "MVP", "2 fois", "Deux MVP avec Cleveland.", "2x MVP in Cleveland"),
         F("2016", "3-1", "remontée en finale", "En 2016, mené 3 à 1 en finale contre Golden State. Il remonte.", "First to come back from 3-1 in the Finals"),
         F("2016", "LE 1ER TITRE", "du club", "Le premier titre de l'histoire des Cavs.", "First title in franchise history")]),
      ],
      sources=['https://www.basketball-reference.com/playoffs/2016-nba-finals-cavaliers-vs-warriors.html', 'https://www.basketball-reference.com/players/p/pricema01.html']),

 dict(n=17, slug="fr30_17-blazers", team="Trail Blazers", team_full="Portland Trail Blazers", de="des Blazers", hashtag="ripcity",
      publish="2026-12-12 21:00",
      teaser="71 points en un match. Record du club.",
      cands=[
       P("Bill Walton", "1974 – 1978", [
         F("1977", "CHAMPION", "+ MVP des finales", "En 1977, champion et MVP des finales.", "1977 champion + Finals MVP"),
         F("1978", "MVP", "", "Et MVP l'année suivante.", "1978 MVP")]),
       P("Clyde Drexler", "1983 – 1995", [
         F("1990 · 1992", "2 FINALES", "", "Deux finales avec Portland, en 1990 et 1992.", "2 Finals"),
         F("8 FOIS", "ALL-STAR", "avec Portland", "Huit fois All-Star avec les Blazers.", "8x All-Star in Portland")]),
       P("Damian Lillard", "2012 – 2023, 2025 – ...", [
         F("2019", "LE BUZZER", "à 11 mètres", "En 2019, il élimine OKC sur un tir à plus de 11 mètres.", "Series-ending 37-footer"),
         F("2023", "71 POINTS", "record du club", "En 2023, 71 points. Record du club.", "71 points, franchise record"),
         F("N°1", "MARQUEUR DU CLUB", "de tous les temps", "Meilleur marqueur de l'histoire des Blazers. Et il est revenu.", "All-time leading scorer. And he came back")]),
      ],
      sources=['https://www.nba.com/news/damian-lillard-scores-career-high-franchise-record-71-points-in-win-over-rockets', 'https://global.espn.com/nba/story/_/id/26592185/lillard-37-foot-buzzer-shot-last-word', 'https://www.opb.org/article/2026/10/13/damian-lillard-is-back-on-the-court-for-the-trail-blazers-with-something-to-prove/', 'https://www.nba.com/history/legends/profiles/bill-walton']),

 dict(n=18, slug="fr30_18-clippers", team="Clippers", team_full="LA Clippers", de="des Clippers", hashtag="clippers",
      publish="2026-12-13 21:00",
      teaser="De 2011 à 2017 : six saisons, six fois en playoffs.",
      cands=[
       P("Bob McAdoo", "1972 – 1976 (Buffalo)", [
         F("1975", "MVP", "Buffalo Braves", "En 1975, il est MVP. Le club s'appelait encore les Buffalo Braves.", "1975 MVP with the Buffalo Braves"),
         F("3 FOIS", "MEILLEUR MARQUEUR", "de suite", "Trois titres de meilleur marqueur de suite.", "3 straight scoring titles")]),
       P("Blake Griffin", "2010 – 2018", [
         F("2011", "ROOKIE DE L'ANNÉE", "", "Rookie de l'année en 2011.", "2011 Rookie of the Year"),
         F("2011", "LE SAUT", "par-dessus une voiture", "La même année, il gagne le concours de dunks en sautant par-dessus une voiture.", "Dunk contest over a car")]),
       P("Chris Paul", "2011 – 2017, 2025", [
         F("6 SAISONS", "6 FOIS PLAYOFFS", "", "De 2011 à 2017, six saisons à LA. Six fois en playoffs.", "6 seasons, 6 playoff trips"),
         F("2014 · 2015", "MEILLEUR PASSEUR", "de la ligue", "Deux fois meilleur passeur de la ligue.", "2 assist titles"),
         F("LOB CITY", "LE CHEF", "", "Le cerveau de Lob City.", "")]),
      ],
      sources=['https://www.nba.com/news/chris-paul-clippers-part-ways', 'https://www.nba.com/news/regular-season-kia-nba-most-valuable-player-award-winners-la-clippers', 'https://andscape.com/features/blake-griffin-jumps-over-a-kia-and-other-memories-from-the-2011-slam-dunk-contest/']),

 dict(n=19, slug="fr30_19-hawks", team="Hawks", team_full="Atlanta Hawks", de="des Hawks", hashtag="atlantahawks",
      publish="2026-12-14 21:00",
      cta="Bob Pettit nous a quittés en septembre, à 93 ans. D'accord ? Sinon, donne ton choix en commentaire.",
      teaser="Le seul titre de l'histoire du club. C'était lui.",
      cands=[
       P("Dikembe Mutombo", "1996 – 2001", [
         F("1997 · 1998", "DÉFENSEUR DE L'ANNÉE", "à Atlanta", "Deux fois défenseur de l'année à Atlanta.", "2x DPOY in Atlanta"),
         F("NON NON NON", "LE DOIGT", "", "Et le doigt qui dit non.", "The finger wag")]),
       P("Dominique Wilkins", "1982 – 1994", [
         F("1986", "MEILLEUR MARQUEUR", "de la ligue", "Meilleur marqueur de la ligue en 1986.", "1986 scoring title"),
         F("1985 · 1990", "CONCOURS DE DUNKS", "2 victoires", "Deux concours de dunks gagnés.", "2x Dunk Contest champion")]),
       P("Bob Pettit", "1954 – 1965", [
         F("1956", "1ER MVP", "de l'histoire", "Le tout premier MVP de l'histoire de la NBA, en 1956.", "First MVP in NBA history"),
         F("1959", "MVP", "encore", "Et encore MVP en 1959.", "2x MVP"),
         F("1958", "CHAMPION", "50 pts au match 6", "En 1958, il met 50 points au match 6 de la finale. Titre.", "50 in the title-clinching game")]),
      ],
      sources=['https://www.nba.com/news/history-top-moments-bob-pettit-hawks-1958', 'https://www.nba.com/news/kia-defensive-player-of-the-year-atlanta-hawks', 'https://www.nbcsports.com/nba/news/bob-pettit-imposing-hawks-great-and-first-nba-mvp-dies-at-93', 'https://www.nba.com/hawks/dominique-wilkins-bio']),

 dict(n=20, slug="fr30_20-nets", team="Nets", team_full="Brooklyn Nets", de="des Nets", hashtag="brooklynnets",
      publish="2026-12-15 21:00",
      teaser="26 victoires. Il arrive. 52 victoires et la finale.",
      cands=[
       P("Brook Lopez", "2008 – 2017", [
         F("N°1", "MARQUEUR DU CLUB", "de tous les temps", "Le meilleur marqueur de l'histoire des Nets.", "Franchise all-time leading scorer"),
         F("9 SAISONS", "NEW JERSEY → BROOKLYN", "", "Neuf saisons, du New Jersey jusqu'à Brooklyn.", "From New Jersey to Brooklyn")]),
       P("Julius Erving", "1973 – 1976 (ABA)", [
         F("1974 · 1976", "2 TITRES ABA", "", "Avant la NBA, les Nets jouaient en ABA. Docteur J leur offre deux titres.", "2 ABA titles"),
         F("3 FOIS", "MVP ABA", "", "Et trois MVP en ABA.", "3x ABA MVP")]),
       P("Jason Kidd", "2001 – 2008", [
         F("2001", "26 → 52", "victoires", "Avant son arrivée : 26 victoires. Sa première saison : 52.", "26 wins to 52"),
         F("2002 · 2003", "2 FINALES", "de suite", "Et deux finales de suite.", "Back-to-back Finals"),
         F("2002", "2E AU VOTE MVP", "", "Deuxième au vote du MVP en 2002.", "MVP runner-up")]),
      ],
      sources=['https://www.nba.com/nets/news/2018/09/03/jason-kidd-and-the-nets-magical-2001-02-season-an-oral-history', 'https://www.nba.com/nets/news/2017/04/10/lopez-passes-williams-nets-all-time-leading-scorer', 'https://www.nba.com/nets/news/2018/09/12/nets-all-time-top-25-no-2-julius-erving']),

 dict(n=21, slug="fr30_21-kings", team="Kings", team_full="Sacramento Kings", de="des Kings", hashtag="sacramentokings",
      publish="2026-12-16 21:00",
      teaser="Triple-double de moyenne. 55 ans avant Westbrook.",
      cands=[
       P("Mitch Richmond", "1991 – 1998", [
         F("6 FOIS", "ALL-STAR", "de suite", "Six fois All-Star de suite avec Sacramento.", "6 straight All-Star games"),
         F("1995", "MVP DU ALL-STAR GAME", "", "MVP du All-Star Game en 1995.", "1995 All-Star MVP")]),
       P("Chris Webber", "1998 – 2005", [
         F("2002", "61 VICTOIRES", "record du club", "En 2002, 61 victoires. Record du club.", "61 wins, franchise record"),
         F("2002", "FINALE DE CONF.", "match 7", "Et une finale de conférence perdue au match 7 contre les Lakers.", "Game 7 of the West finals")]),
       P("Oscar Robertson", "1960 – 1970 (Cincinnati)", [
         F("1962", "TRIPLE-DOUBLE", "de moyenne", "En 1962, le club joue à Cincinnati. Et lui tourne en triple-double de moyenne.", "Averaged a triple-double"),
         F("1964", "MVP", "", "MVP en 1964.", "1964 MVP"),
         F("55 ANS", "AVANT WESTBROOK", "", "Il faudra attendre 55 ans pour revoir ça.", "55 years before Westbrook")]),
      ],
      sources=['https://www.nba.com/history/legends/profiles/oscar-robertson', 'https://www.nba.com/news/history-season-review-1961-62', 'https://www.nba.com/kings/history-mitch-richmond', 'https://www.nba.com/kings/blog/on-this-date-kings-history-kings-wcf']),

 dict(n=22, slug="fr30_22-raptors", team="Raptors", team_full="Toronto Raptors", de="des Raptors", hashtag="wethenorth",
      publish="2026-12-17 21:00",
      teaser="Meilleur passeur, intercepteur et shooteur à 3 points du club.",
      cands=[
       P("Vince Carter", "1998 – 2004", [
         F("1999", "ROOKIE DE L'ANNÉE", "", "Rookie de l'année en 1999.", "1999 Rookie of the Year"),
         F("2000", "CONCOURS DE DUNKS", "", "Et le concours de dunks de l'an 2000. Légendaire.", "2000 Dunk Contest")]),
       P("Kawhi Leonard", "2018 – 2019", [
         F("2019", "LE TIR", "4 rebonds sur le cercle", "Un tir au buzzer qui rebondit quatre fois sur le cercle.", "The four-bounce buzzer-beater"),
         F("2019", "CHAMPION", "+ MVP des finales", "Champion et MVP des finales. En une seule saison.", "Champion + Finals MVP in one season")]),
       P("Kyle Lowry", "2012 – 2021", [
         F("6 FOIS", "ALL-STAR", "de suite", "Six fois All-Star de suite.", "6 straight All-Star games"),
         F("N°1", "PASSES · INTERS · 3 PTS", "du club", "Meilleur passeur, intercepteur et shooteur à 3 points de l'histoire du club.", "Franchise leader in assists, steals, threes"),
         F("2019", "LE 1ER TITRE", "du club", "Et le premier titre des Raptors.", "First title in franchise history")]),
      ],
      sources=['https://www.nba.com/raptors/news/kyle-lowry-announces-retirement', 'https://www.nba.com/news/top-5-all-time-toronto-raptors-steals-leaders', 'https://www.espn.com/nba/story/_/id/26735155/kawhi-ousts-sixers-unprecedented-shot']),

 dict(n=23, slug="fr30_23-pacers", team="Pacers", team_full="Indiana Pacers", de="des Pacers", hashtag="pacers",
      publish="2026-12-18 21:00",
      teaser="18 saisons. Un seul maillot.",
      cands=[
       P("Mel Daniels", "1968 – 1974 (ABA)", [
         F("1969 · 1971", "MVP ABA", "2 fois", "Deux fois MVP en ABA.", "2x ABA MVP"),
         F("1970 · 1972 · 1973", "3 TITRES ABA", "", "Et trois titres avec les Pacers.", "3 ABA titles")]),
       P("Tyrese Haliburton", "2022 – ...", [
         F("2024", "MEILLEUR PASSEUR", "de la ligue", "Meilleur passeur de la ligue en 2024.", "2024 assists leader"),
         F("2025", "LA FINALE", "", "Et en 2025, il emmène Indiana en finale.", "Led Indiana to the 2025 Finals")]),
       P("Reggie Miller", "1987 – 2005", [
         F("18 SAISONS", "UN SEUL CLUB", "", "Dix-huit saisons. Un seul club.", "18 seasons, one team"),
         F("1995", "8 POINTS", "en 9 secondes", "8 points en moins de 9 secondes au Madison Square Garden.", "8 points in 9 seconds"),
         F("N°1", "MARQUEUR DU CLUB", "de tous les temps", "Et le meilleur marqueur de l'histoire des Pacers.", "Franchise all-time leading scorer")]),
      ],
      sources=['https://www.nba.com/pacers/eight-points-about-8-points-9-seconds', 'https://www.nba.com/history/legends/profiles/reggie-miller', 'https://www.espn.com/nba/story/_/id/14011816/mel-daniels-hall-fame-center-indiana-pacers-dies-age-71', 'https://www.nba.com/pacers/news/player-review-2025-tyrese-haliburton']),

 dict(n=24, slug="fr30_24-grizzlies", team="Grizzlies", team_full="Memphis Grizzlies", de="des Grizzlies", hashtag="grizzlies",
      publish="2026-12-19 21:00",
      teaser="Défenseur de l'année. Une première pour le club.",
      cands=[
       P("Ja Morant", "2019 – 2026", [
         F("2020", "ROOKIE DE L'ANNÉE", "", "Rookie de l'année en 2020.", "2020 Rookie of the Year"),
         F("2022", "MEILLEURE PROGRESSION", "", "Et joueur ayant le plus progressé en 2022.", "2022 Most Improved Player")]),
       P("Mike Conley", "2007 – 2019", [
         F("12 SAISONS", "À MEMPHIS", "", "Douze saisons à Memphis.", "12 seasons in Memphis"),
         F("N°1", "MARQUEUR DU CLUB", "de tous les temps", "Meilleur marqueur et meilleur passeur de l'histoire du club.", "Franchise leader in points and assists")]),
       P("Marc Gasol", "2008 – 2019", [
         F("2008", "L'ÉCHANGE", "contre son frère Pau", "En 2008, ses droits arrivent dans l'échange de son frère Pau.", "Acquired in the Pau Gasol trade"),
         F("2013", "DÉFENSEUR DE L'ANNÉE", "", "En 2013, défenseur de l'année. Une première pour le club.", "2013 Defensive Player of the Year"),
         F("2013", "FINALE DE CONF.", "", "La même année, la première finale de conférence des Grizzlies.", "First conference finals")]),
      ],
      sources=['https://pr.nba.com/marc-gasol-2012-13-kia-nba-defensive-player-of-the-year-award', 'https://www.nba.com/news/memphis-grizzlies-all-time-assist-leaders', 'https://www.landofbasketball.com/all_time_leaders/grizzlies/points_total_career_rs.htm', 'https://www.nba.com/news/blazers-grizzlies-ja-morant-trade']),

 dict(n=25, slug="fr30_25-wolves", team="Timberwolves", team_full="Minnesota Timberwolves", de="des Wolves", hashtag="timberwolves",
      publish="2026-12-20 21:00",
      teaser="Drafté directement du lycée. MVP 9 ans plus tard.",
      cands=[
       P("Karl-Anthony Towns", "2015 – 2024", [
         F("2016", "ROOKIE DE L'ANNÉE", "à l'unanimité", "Rookie de l'année à l'unanimité en 2016.", "Unanimous Rookie of the Year"),
         F("2022", "CONCOURS À 3 PTS", "un pivot", "Et un pivot qui gagne le concours à 3 points.", "A center winning the 3-point contest")]),
       P("Anthony Edwards", "2020 – ...", [
         F("2020", "1ER CHOIX", "de la draft", "Premier choix de la draft 2020.", "No. 1 pick"),
         F("2024 · 2025", "2 FINALES DE CONF.", "de suite", "Deux finales de conférence de suite.", "Back-to-back conference finals")]),
       P("Kevin Garnett", "1995 – 2007, 2015 – 2016", [
         F("1995", "DU LYCÉE", "à la NBA", "En 1995, il passe directement du lycée à la NBA.", "Straight out of high school"),
         F("2004", "MVP", "", "En 2004, il est MVP.", "2004 MVP"),
         F("2004", "FINALE DE CONF.", "la 1re du club", "Et il emmène Minnesota en finale de conférence pour la première fois.", "First conference finals")]),
      ],
      sources=['https://www.basketball-reference.com/players/g/garneke01.html', 'https://pr.nba.com/karl-anthony-towns-2015-16-kia-nba-rookie-year-award', 'https://www.nba.com/timberwolves/celebrating-25th-anniversary-1995-nba-draft']),

 dict(n=26, slug="fr30_26-pelicans", team="Pelicans", team_full="New Orleans Pelicans", de="des Pelicans", hashtag="pelicans",
      publish="2026-12-21 21:00",
      teaser="59 points et 20 rebonds. Dans le même match.",
      cands=[
       P("Chris Paul", "2005 – 2011", [
         F("2006", "ROOKIE DE L'ANNÉE", "", "Rookie de l'année en 2006.", "2006 Rookie of the Year"),
         F("2008", "2E AU VOTE MVP", "", "Deuxième au vote du MVP en 2008.", "2008 MVP runner-up")]),
       P("Zion Williamson", "2019 – ...", [
         F("2019", "1ER CHOIX", "de la draft", "Premier choix de la draft 2019.", "No. 1 pick"),
         F("2021", "ALL-STAR", "à 20 ans", "All-Star dès sa deuxième saison.", "All-Star in his second season")]),
       P("Anthony Davis", "2012 – 2019", [
         F("2012", "1ER CHOIX", "de la draft", "Premier choix de la draft 2012.", "No. 1 pick"),
         F("2016", "59 PTS · 20 REB", "", "En 2016, 59 points et 20 rebonds dans le même match.", "59 points, 20 rebounds"),
         F("N°1", "MARQUEUR DU CLUB", "de tous les temps", "Et le meilleur marqueur de l'histoire du club.", "Franchise all-time leading scorer")]),
      ],
      sources=['https://www.nba.com/news/top-5-all-time-new-orleans-pelicans-scoring-leaders', 'https://www.espn.com/nba/recap/_/gameId/400828710', 'https://www.nba.com/pelicans/news/zion-williamson-selected-2021-nba-all-star-game']),

 dict(n=27, slug="fr30_27-magic", team="Magic", team_full="Orlando Magic", de="du Magic", hashtag="orlandomagic",
      publish="2026-12-22 21:00",
      teaser="Trois fois défenseur de l'année. De suite.",
      cands=[
       P("Shaquille O'Neal", "1992 – 1996", [
         F("1993", "ROOKIE DE L'ANNÉE", "", "Rookie de l'année en 1993.", "1993 Rookie of the Year"),
         F("1995", "LA FINALE", "à 23 ans", "Et la finale en 1995, à 23 ans.", "1995 Finals at 23")]),
       P("Tracy McGrady", "2000 – 2004", [
         F("2003 · 2004", "MEILLEUR MARQUEUR", "2 fois", "Deux titres de meilleur marqueur de la ligue.", "2 scoring titles"),
         F("2003", "32,1 PTS", "de moyenne", "32,1 points de moyenne en 2003.", "32.1 PPG")]),
       P("Dwight Howard", "2004 – 2012", [
         F("2009 · 2010 · 2011", "DÉFENSEUR DE L'ANNÉE", "3 fois de suite", "Trois fois défenseur de l'année. De suite.", "3 straight DPOY"),
         F("2009", "LA FINALE", "", "La finale en 2009.", "2009 Finals"),
         F("N°1", "POINTS · REBONDS · CONTRES", "du club", "Meilleur marqueur, rebondeur et contreur de l'histoire du Magic.", "Franchise leader in points, rebounds, blocks")]),
      ],
      sources=['https://www.nba.com/magic/news/dwight-howard-to-be-inducted-into-orlando-magic-hall-of-fame-20250306', 'https://www.nba.com/news/orlando-magic-single-season-points-per-game-leaders', 'https://www.landofbasketball.com/nba_players_rankings/magic/dwight_howard.htm']),

 dict(n=28, slug="fr30_28-hornets", team="Hornets", team_full="Charlotte Hornets", de="des Hornets", hashtag="hornets",
      publish="2026-12-23 21:00",
      teaser="60 points. Record du club.",
      cands=[
       P("Larry Johnson", "1991 – 1996", [
         F("1992", "ROOKIE DE L'ANNÉE", "", "Rookie de l'année en 1992.", "1992 Rookie of the Year"),
         F("GRANDMAMA", "LA PUB", "", "Et Grandmama, son personnage culte des pubs Converse.", "Grandmama")]),
       P("LaMelo Ball", "2020 – 2026", [
         F("2021", "ROOKIE DE L'ANNÉE", "", "Rookie de l'année en 2021.", "2021 Rookie of the Year"),
         F("2022", "ALL-STAR", "à 20 ans", "All-Star à 20 ans.", "All-Star at 20")]),
       P("Kemba Walker", "2011 – 2019", [
         F("2018", "60 POINTS", "record du club", "En 2018, 60 points contre les Sixers. Record du club.", "60 points, franchise record"),
         F("3 FOIS", "ALL-STAR", "avec Charlotte", "Trois fois All-Star avec Charlotte.", "3x All-Star in Charlotte"),
         F("N°1", "MARQUEUR DU CLUB", "de tous les temps", "Et le meilleur marqueur de l'histoire des Hornets.", "Franchise all-time leading scorer")]),
      ],
      sources=['https://www.si.com/nba/2018/11/17/kemba-walker-60-points-hornets-record-overtime-loss', 'https://www.nba.com/news/top-5-all-time-charlotte-hornets-scoring-leaders', 'https://www.nba.com/news/lamelo-ball-trade-timberwolves-2026', 'https://www.nba.com/hornets/when-lj-ruled-city']),

 dict(n=29, slug="fr30_29-wizards", team="Wizards", team_full="Washington Wizards", de="des Wizards", hashtag="wizards",
      publish="2026-12-24 21:00",
      teaser="Rookie de l'année et MVP. La même saison.",
      cands=[
       P("John Wall", "2010 – 2020", [
         F("2010", "1ER CHOIX", "de la draft", "Premier choix de la draft 2010.", "No. 1 pick"),
         F("N°1", "PASSES · INTERS", "du club", "Meilleur passeur et intercepteur de l'histoire du club.", "Franchise leader in assists and steals")]),
       P("Elvin Hayes", "1972 – 1981", [
         F("1978", "CHAMPION", "", "Champion en 1978.", "1978 champion"),
         F("3", "FINALES", "en 1975, 1978, 1979", "Trois finales avec Washington.", "3 Finals")]),
       P("Wes Unseld", "1968 – 1981", [
         F("1969", "ROOKIE + MVP", "la même saison", "En 1969, il est rookie de l'année et MVP. La même saison.", "Rookie of the Year and MVP in the same season"),
         F("2", "SEULEMENT", "avec Wilt", "Seul Wilt Chamberlain avait fait ça avant lui.", "Only Wilt did it before"),
         F("1978", "MVP DES FINALES", "", "Et en 1978, MVP des finales.", "1978 Finals MVP")]),
      ],
      sources=['https://www.nba.com/news/legendary-moments-wes-unseld-mvp-rookie-year-1969', 'https://www.nba.com/history/legends/profiles/wes-unseld', 'https://www.nba.com/history/legends/profiles/elvin-hayes', 'https://www.nba.com/news/top-5-all-time-washington-wizards-steals-leaders']),

 dict(n=30, slug="fr30_30-knicks", team="Knicks", team_full="New York Knicks", de="des Knicks", hashtag="knicks",
      publish="2026-12-25 21:00",
      teaser="45 points dans le match du titre. Le premier depuis 1973.",
      cta="Dernier épisode. D'accord ? Et quelle série tu veux maintenant ? Dis-le en commentaire.",
      outro={"top": "30 FRANCHISES", "sub": "C'EST FINI", "tag": "abonne-toi"},
      cands=[
       P("Patrick Ewing", "1985 – 2000", [
         F("N°1", "POINTS · REBONDS · CONTRES", "du club", "Meilleur marqueur, rebondeur et contreur de l'histoire des Knicks.", "Franchise leader in points, rebounds, blocks"),
         F("1994", "LA FINALE", "sans la bague", "La finale en 1994. Mais jamais la bague.", "1994 Finals, no ring")]),
       P("Willis Reed", "1964 – 1974", [
         F("1970", "MVP x3", "saison · All-Star · finales", "En 1970 : MVP, MVP du All-Star Game et MVP des finales. Le premier de l'histoire.", "MVP, All-Star MVP, Finals MVP"),
         F("1970", "LE RETOUR", "blessé, match 7", "Et ce match 7 où il entre blessé sur le parquet.", "The Game 7 walkout")]),
       P("Jalen Brunson", "2022 – ...", [
         F("2026", "CHAMPION", "1er titre depuis 1973", "En juin 2026, les Knicks sont champions. Leur premier titre depuis 1973.", "First title since 1973"),
         F("2026", "MVP DES FINALES", "à l'unanimité", "Brunson est MVP des finales. À l'unanimité.", "Unanimous Finals MVP"),
         F("MATCH 5", "45 POINTS", "dans le match du titre", "Avec 45 points dans le match du titre.", "45 in the clincher")]),
      ],
      sources=['https://africa.espn.com/nba/story/_/id/49056933/knicks-brunson-seals-finals-mvp-honors-45-points-game-5', 'https://www.thescore.com/nba/news/3553419/knicks-brunson-named-finals-mvp', 'https://www.basketball-reference.com/teams/NYK/leaders_career.html', 'https://www.nba.com/history/legends/profiles/willis-reed']),
]
