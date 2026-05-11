# GPIO-Belegung – Dr. Bigber (Pi 400)

Das Skript verwendet `GPIO.setmode(GPIO.BOARD)` → **Pin-Nummern entsprechen den physikalischen Positionen am 40-Pin-Header**, nicht den BCM-GPIO-Nummern.

## Benötigte Pins

| Funktion       | BOARD-Pin | BCM-GPIO | Hinweis                              |
|----------------|-----------|----------|--------------------------------------|
| Taster-Eingang | **18**    | GPIO 24  | `GPIO.IN`, interner Pull-Down aktiv  |
| 3,3 V          | 1 oder 17 | —        | andere Seite des Tasters             |
| GND (optional) | 6, 9, 14… | —        | nur falls externer Pull-Down nötig   |

## Verkabelung des Tasters

```
   3,3 V (Pin 1 oder 17) ──┐
                          [Taster]
   GPIO-Eingang (Pin 18) ──┘
```

- **Nicht gedrückt:** interner Pull-Down zieht Pin 18 auf LOW → `GPIO.input(18) == 0`
- **Gedrückt:** 3,3 V liegt an Pin 18 an → `GPIO.input(18) == 1` → löst im Spiel den „irk"-Effekt aus (gleiche Wirkung wie Leertaste)

Ein zusätzlicher Widerstand ist nicht nötig, da der Pull-Down intern im Pi aktiviert wird (`pull_up_down=GPIO.PUD_DOWN`).

## Pinout-Übersicht (relevanter Ausschnitt)

```
       3V3  (1) (2)  5V
     GPIO2  (3) (4)  5V
     GPIO3  (5) (6)  GND
     GPIO4  (7) (8)  GPIO14
       GND  (9) (10) GPIO15
    GPIO17 (11) (12) GPIO18
    GPIO27 (13) (14) GND
    GPIO22 (15) (16) GPIO23
       3V3 (17) (18) GPIO24   ← Taster hier
    GPIO10 (19) (20) GND
```

→ Taster zwischen **Pin 17 (3V3)** und **Pin 18 (GPIO24)** ist die kürzeste, direkt nebeneinanderliegende Verdrahtung.
