import pygame
import sys
import random
import time
import math 
import RPi.GPIO as GPIO

GPIO.setmode(GPIO.BOARD)

#input Ding
GPIO.setup(18,GPIO.IN,pull_up_down= GPIO.PUD_DOWN)


# Initialisierung von Pygame
pygame.init()

phase = 0
stanZeit = 30
tatZeit = stanZeit
tempTempus = -10

xCoords = (811,880,962,1038,1109,1136,1187,1213,1265,1291,1341,1384,1412,1438,1481,1510,1582,1662,1736,1820)
yCoords = (778,778,778,778,778,828,723,778,778,567,979,679,765,734,828,778,778,778,778,778)
acKoord = 0;
farbeRot = pygame.Color(255,50,50)
farbeBlau = pygame.Color(50,50,255)
farbeSchrift = pygame.Color(250,250,250)

transparent_surface = pygame.Surface((1020, 433), pygame.SRCALPHA)
transparent_surface.fill((0, 0, 0, 20))  # 128 für 50% Transparenz

soundH1 = pygame.mixer.Sound("normalHeart.wav")
soundH2 = pygame.mixer.Sound("excitedHeart.wav")
soundIrk = pygame.mixer.Sound("irk.wav")
soundEnds = [pygame.mixer.Sound("GoodEnding.wav")]
soundEnds.append(pygame.mixer.Sound("BadEnding.wav"))

bildBackfull = pygame.image.load('backFull2.png')
bildRotRahmen = pygame.image.load('RahmenRot.png')
bildWeisRahmen = pygame.image.load('RahmenWeis.png')
bildFaceHappy = pygame.image.load('faceHappy.png')
bildFaceSad = pygame.image.load('faceSad.png')
bildAnmerkung = pygame.image.load('anmerkung.png')


# Virtuelle Zeichenfläche (Design-Auflösung, an der alle Koordinaten ausgerichtet sind)
WIDTH, HEIGHT = 1920, 1080
# Echte Fenstergröße — beim Start etwas kleiner, vom Nutzer frei skalierbar
screen = pygame.display.set_mode((1280, 720), pygame.RESIZABLE)
win = pygame.Surface((WIDTH, HEIGHT))
pygame.display.set_caption("Dr. Bigber")
win.blit(bildBackfull,(0,0))


font = pygame.font.SysFont(None,200)

YDinger = (778,778)

def malZeit(zeit,farbe):
    printtext = font.render(str(zeit),True,farbe)
    pygame.draw.rect(win,(72,73,97),(38,326,487,151))
    win.blit(printtext,(50,343))

def setZeit(richtung):
    global tatZeit
    tatZeit = max(0,tatZeit+richtung)
    malZeit(tatZeit,farbeSchrift)

malZeit(tatZeit,farbeSchrift)
drawFarbe = farbeBlau

def drawGesicht(modus):
    pygame.draw.circle(win,(255,255,255),(310,585),50) #leerer Kreis

    if(modus == 1): win.blit(bildFaceHappy,(270,560))
    elif(modus == -1): win.blit(bildFaceSad,(272,553))

def drawAnmerkung(modus):
    if(modus): win.blit(bildAnmerkung,(1310,155))
    else: pygame.draw.rect(win,(72,73,97),(1308,145,150,70))


def changeTo0():
    global phase
    global drawFarbe
    global tatZeit
    phase = 0
    drawFarbe = farbeBlau
    tatZeit = stanZeit
    soundEnds[random.randint(0,len(soundEnds)-1)].play()
    malZeit(tatZeit,farbeSchrift)
    win.blit(bildWeisRahmen,(774,498))
    drawGesicht(0)
    drawAnmerkung(False)




# Hauptschleife
running = True
while running:
    win.blit(bildBackfull, (0, 0))  # Hintergrund immer zuerst zeichnen
    # Überprüfen, ob das Programm beendet werden soll
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_e:
                running = False
                break
            if phase == 0 and event.key == pygame.K_UP:  # Wenn in Phase 0 nach oben gedrückt wird
                setZeit(5)
            elif phase == 0 and event.key == pygame.K_DOWN:  # Wenn in Phase 0 nach oben gedrückt wird
                setZeit(-5)
            elif phase == 0 and event.key == pygame.K_RETURN: #Phasenwechsel 0 -> 1
                phase = 1
                drawFarbe = farbeRot
                startzeit = time.time()
                tempTempus = -10
                drawGesicht(1)
            elif phase == 1 and event.key == pygame.K_ESCAPE: #Phasenwechsel 1 -> 0
                changeTo0()

    if(phase == 0):     #Überprüfung in Phase 0 (laufend)
        altY = YDinger[1]
        YDinger = (altY,778)

    if(phase == 1):     #Überprüfung in Phase 1 (laufend)
        keys = pygame.key.get_pressed()
        if keys[pygame.K_SPACE] or GPIO.input(18)==1: 
            randomMode = True
            soundIrk.play()
            win.blit(bildRotRahmen,(774,498))
            drawGesicht(-1)
            drawAnmerkung(True)
        else: 
            randomMode = False
            win.blit(bildWeisRahmen,(774,498))
            drawGesicht(1)
            drawAnmerkung(False)


        
        altY = YDinger[1]
        if(randomMode): 
            YDinger = (altY,random.randint(567,979))
        else: 
            YDinger = (altY,yCoords[acKoord+1])
        
        #Zeit runterzählen
        if(tatZeit>0):
            gelaufZeit = tatZeit- math.floor(time.time()-startzeit)
            if(tempTempus != gelaufZeit): malZeit(gelaufZeit,farbeSchrift)
            if(gelaufZeit<1): changeTo0()
            tempTempus = gelaufZeit
        else: gelaufZeit = 100



    XDinger = (xCoords[acKoord],xCoords[acKoord+1])

    win.blit(transparent_surface, (811, 557))
    pygame.draw.line(win,drawFarbe,(XDinger[0],YDinger[0]),(XDinger[1],YDinger[1]),20)
    pygame.draw.rect(win,drawFarbe,(XDinger[1]-10,YDinger[1]-10,20,20))
    if(acKoord<len(xCoords)-2): acKoord += 1
    else: acKoord = 0

    if(acKoord == 7 and phase == 1):
        if(gelaufZeit<6): soundH2.play()
        else:soundH1.play() 
    
    
    
    win_w, win_h = screen.get_size()
    scale = min(win_w / WIDTH, win_h / HEIGHT)
    scaled_w, scaled_h = int(WIDTH * scale), int(HEIGHT * scale)
    scaled_surf = pygame.transform.smoothscale(win, (scaled_w, scaled_h))
    screen.fill((0, 0, 0))
    screen.blit(scaled_surf, ((win_w - scaled_w) // 2, (win_h - scaled_h) // 2))
    pygame.display.update()  # Bildschirm aktualisieren
    time.sleep(0.035)
                    

# Pygame beenden
pygame.quit()
GPIO.cleanup()
sys.exit()
