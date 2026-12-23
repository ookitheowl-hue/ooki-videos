# Ooki the Owl - handleiding voor elke nieuwe video

Kanaal: Ooki the Owl, UCuLv-YBt6TCqlH-9YR72K5A. Engels, voor peuters en kleuters. Alles gratis: geen betaalde AI-tools.

## Vaste stijl
- Mascotte: Ooki, altijd `owl()` uit `ooki.py`, rechts in beeld (x~1590, y~750). Nooit een ander uiterlijk.
- Stem A via `ooki_audio.Track.speak`. Losse woorden worden vanzelf schoon geknipt.
- 1920x1080, 30 fps, 3 tot 4 minuten. Vrolijke, korte zinnen. Na elke vraag 3 seconden stilte om te antwoorden.
- Begin: "Hello, friends!" en het thema. Einde: "Bye bye! See you next time!" met confetti.

## Regels voor elke video
1. Ander thema dan alles in `videos.json`, met eigen scenes, eigen voorwerpen en eigen melodie. Niet alleen woorden of plaatjes wisselen in een oude video (YouTube weert massaproductie).
2. Populaire video's zijn alleen inspiratie voor het THEMA. Nooit figuren, titels, liedjes, melodieen of beelden van anderen gebruiken. Oude kinderliedjes alleen als ze zeker rechtenvrij zijn.
3. Veilig voor heel jonge kinderen: niets engs, geen geweld, geen merken, geen gevaarlijke dingen om na te doen, geen flitsende beelden of harde geluiden.
4. Feiten moeten kloppen (tellen, kleuren, letters, dierengeluiden). Het aantal voorwerpen in beeld moet gelijk zijn aan het getal dat gezegd wordt.
5. Geen misleidende titel of thumbnail. Thumbnail 1280x720, onder 2 MB, met Ooki en grote tekst.

## Werkwijze
1. `bash setup.sh`; werk in de map `werk/`.
2. Voorbeeld: `examples/count_to_10_audio.py` en `examples/count_to_10_video.py`. Tekenhulp in `ooki.py` (ell, text, apple, duck, balloon, star, sun, clouds, num, grad, grab, start, iris, confetti, cheer, stills, render).
3. Maak eerst het geluid; `speak` mag geen OVERLAP melden. Mond: `mouth.npy`.
4. Bekijk met `stills(...)` minstens 12 momenten, ook elke scene en elke overgang. Tekst mag niets bedekken of buiten beeld vallen. Dieren moeten herkenbaar en lief zijn.
5. Render. Controleer daarna: duur, geluid aanwezig, beelden uit het eindbestand, en `python3 luister.py video.mp4`.
6. Gaat een controle fout en lukt herstellen niet: NIET uploaden, wel melden.
7. `bash deel.sh video.mp4 thumbnail.png` geeft openbare links voor de upload.
8. Zet de scripts in `examples/`, vul `videos.json` aan en push naar `main`. Nooit persoonlijke gegevens of wachtwoorden in deze repo: hij is openbaar.

## Publicatie (tijd in het Verenigd Koninkrijk)
Maandag 14:00, woensdag 14:00, zaterdag 09:00. De video wordt de avond ervoor gemaakt en als prive ingepland.
