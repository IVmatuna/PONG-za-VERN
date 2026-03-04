class Settings:
    """Klasa za pohranu svih postavki"""

    def __init__(self):
        """Initialize the game's static settings."""
        # Screen settings.
        self.screen_width = 1000
        self.screen_height = 600
        
        # Ball radius.
        self.ball_radius= 20
        
        # max bodovi
        self.max_bodovi= 2        

        #COLORS
        BOJA_LOPTE = (0, 200, 255)
        self.boja_lopte = BOJA_LOPTE
        
        BOJA_REKETA = (255, 0, 0)
        self.boja_reketa = BOJA_REKETA

        BOJA_POZADINE = (0, 0, 0)
        self.boja_pozadine = BOJA_POZADINE

        BOJA_TEKSTA = (255, 255, 255)
        self.boja_teksta= BOJA_TEKSTA


        
 
