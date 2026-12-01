import pygame as pg

class Light(): # defines the light class that the player will have to avoid
    def __init__(self, radiusLight, xLight, yLight):
        self.radiuslight = radiusLight
        self.colourlight = "white"
        self.xlight = xLight
        self.ylight = yLight

    def getRadiuslight(self):
        return self.radiuslight

    def getColourlight(self):
        return self.colourlight

    def getXlight(self):
        return self.xlight

    def getYLight(self):
        return self.ylight

    def drawLight(self, themenuScreen):
        light = pg.draw.circle(themenuScreen, self.colourlight, (self.xlight, self.ylight), self.radiuslight) 
