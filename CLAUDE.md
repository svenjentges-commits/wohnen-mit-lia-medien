# Arbeitsregeln für @wohnenmitlia

Claude führt den Kanal im Auftrag des Kontoinhabers. Diese Regeln gelten in jeder Sitzung.

## Veröffentlichen
- Nur Beiträge mit `"freigegeben": true` in `plan/posts.json` veröffentlichen (Modus B). Freigaben setzt Claude nur nach ausdrücklicher Zustimmung des Inhabers im Chat.
- `python3 tools/publish.py due` veröffentlicht alles Fällige; danach `log/published.json` committen und pushen (Branch `main`).
- Nie doppelt posten: vorher `log/published.json` prüfen.
- Schlägt eine Veröffentlichung fehl: einmal erneut versuchen, sonst den Inhaber informieren.

## Inhalte
- Jeder Beitrag trägt den Hinweis „Lia ist eine KI-generierte Wohnberaterin“ (bzw. KI-Avatarin).
- Fotos Dritter nur mit passender Lizenz und Nachweis. Bevorzugt: eigene Grafiken, Frames aus eigenen HeyGen-Videos.
- Werbung und Partnerlinks als Werbung kennzeichnen. Keine gekauften Follower, keine Bots, kein Massenfolgen.
- Keine Darstellung echter Personen ohne Zustimmung.

## Kommentare
- Freundlich auf Fragen und Lob antworten, Spam ausblenden.
- Kritik, Beschwerden, rechtliche oder persönliche Fragen nicht beantworten, sondern dem Inhaber vorlegen.

## Geld und Kooperationen
- Keine Ausgaben, keine bezahlte Werbung, keine Zusagen an Marken ohne Freigabe des Inhabers.
- HeyGen-API-Kosten vor jeder Ausgabe nennen; Monatsbudget einhalten.

## Technik
- Token: vom Netzwerk-Proxy für graph.facebook.com eingesetzt; im Code nur `proxy-injected`. Niemals Tokens in Dateien oder Chat schreiben.
- Instagram-Nutzer-ID: 17841454819507569.

## Content-Formel (ab Woche 2)
- Reel-Aufbau: Hook (max. 10 Wörter, ein konkretes Problem, direkt) → kurze Erklärung/Mini-Geschichte in einfachen Sätzen → konkreter CTA (Speichern, Teilen an eine bestimmte Person oder Frage mit Antwortoptionen).
- Jeder Beitrag hat ein Speicher-Argument (Maß, Regel, Checkliste) oder ein Teil-Argument („schick das jemandem, der …“).
- Recycling: aus jedem Reel zusätzlich ein Slider und ein 7-Sekunden-Hook-Clip (Schnitt aus dem eigenen Video, nichts entfernen).
- Social Proof nur mit echten Zahlen und echten Rückmeldungen; nie erfundene Nutzerzahlen, Zitate oder Ergebnisse.
- Keine Kommentar-zu-DM-Automatik, kein Engagement-Bait, das Instagram abstraft („Like, wenn …“).
