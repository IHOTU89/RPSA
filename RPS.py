import random
import pygame


class button ():
    _def__int_(self, x, y, pos ,width,height)
      self .x =x
      self .y =y
       self .width =width
      self .heigth =heigth
      self .pos =Pos
    
     def clicked (self,pos):
       self .pos = pygame.mouse.get_pos()
        if self.pos [0]> self.x and self .pos [0] < self.x + self. width :
       if self.pos[1]>self.y and self.pos[1] < self.y + self.height:
         return True
            return false