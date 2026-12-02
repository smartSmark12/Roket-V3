import pygame as pg

from vuilib.vui_flatpane import flatpane

def convert_to_flatpane(imgs: dict):
    flatpanes = {}
    for i in imgs:
        flatpanes[i] = (flatpane("sprite", imgs, sprite=i))

    return flatpanes