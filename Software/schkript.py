import pygame
import sys
import random
import time
import math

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

transparent_surface = pygame.Surface((1030, 433), pygame.SRCALPHA)
transparent_surface.fill((0, 0, 0, 20))  # 128 für 50% Transparenz

soundH1 = pygame.mixer.Sound("normalHeart.wav")
soundH2 = pygame.mixer.Sound("excitedHeart.wav")
soundIrk = pygame.mixer.Sound("irk.wav")



# Fenstergröße festlegen
WIDTH, HEIGHT = 1920, 1080
win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Dr. Bigber")

font = pygame.font.SysFont(None,200)

YDinger = (778,778)

def malZeit(zeit,farbe):
    printtext = font.render(str(zeit),True,farbe)
    pygame.draw.rect(win,(0,0,0),(0,0,400,400))
    win.blit(printtext,(50,50))

def setZeit(richtung):
    global tatZeit
    tatZeit = max(0,tatZeit+richtung)
    malZeit(tatZeit,farbeSchrift)

malZeit(tatZeit,farbeSchrift)
drawFarbe = farbeBlau

def changeTo0():
    global phase
    global drawFarbe
    global tatZeit
    phase = 0
    drawFarbe = farbeBlau
    tatZeit = stanZeit
    malZeit(tatZeit,farbeSchrift)


# Hauptschleife
running = True
while running:
    # Überprüfen, ob das Programm beendet werden soll
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if phase == 0 and event.key == pygame.K_UP:  # Wenn in Phase 0 nach oben gedrückt wird
                setZeit(5)
            elif phase == 0 and event.key == pygame.K_DOWN:  # Wenn in Phase 0 nach oben gedrückt wird
                setZeit(-5)
            elif phase == 0 and event.key == pygame.K_RETURN: #Phasenwechsel 0 -> 1
                phase = 1
                drawFarbe = farbeRot
                startzeit = time.time()
                tempTempus = -10
            elif phase == 1 and event.key == pygame.K_ESCAPE: #Phasenwechsel 1 -> 0
                changeTo0()

    if(phase == 0):     #Überprüfung in Phase 0 (laufend)
        altY = YDinger[1]
        YDinger = (altY,778)

    if(phase == 1):     #Überprüfung in Phase 1 (laufend)
        keys = pygame.key.get_pressed()
        if keys[pygame.K_SPACE]: 
            randomMode = True
            soundIrk.play()
        else: randomMode = False

        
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

    win.blit(transparent_surface, (801, 557))
    pygame.draw.line(win,drawFarbe,(XDinger[0],YDinger[0]),(XDinger[1],YDinger[1]),20)
    pygame.draw.rect(win,drawFarbe,(XDinger[1]-10,YDinger[1]-10,20,20))
    if(acKoord<len(xCoords)-2): acKoord += 1
    else: acKoord = 0

    if(acKoord == 7 and phase == 1):
        if(gelaufZeit<6): soundH2.play()
        else:soundH1.play() 
    
    
    
    pygame.display.update()  # Bildschirm aktualisieren
    time.sleep(0.05)
                    

# Pygame beenden
pygame.quit()
sys.exit()