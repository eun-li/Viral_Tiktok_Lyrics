import customtkinter as ctk
from customtkinter import CTkFont


ctk.set_appearance_mode("light")  
ctk.set_default_color_theme("blue")


CONFIG = {
    "font_size": 32,             
    "box_width": 360,           
    "box_height": 220,          
    "bg_color": "white",        
    "scroll_speed": 1.5,         
    "spawn_y_spacing": 20,       
}


LYRIC_DATA = [
    {
        "spawn_delay": 2000, 
        "x_offset": -200, 
        "phrases": [("Her ", 1000),("love ", 375), ("is ", 375),("in ", 375),("your \n", 375), ("head", 375)]
    },
    {
        "spawn_delay": 3000, 
        "x_offset": 300, 
        "phrases": [("You ", 375),("lost ", 375),("your ", 375), ("earrings\n", 375), ("in ", 375), ("her ", 375), ("bed", 375)]
    },
    {
        "spawn_delay": 3000, 
        "x_offset": -200, 
        "phrases": [("You ", 375),("couldn't ", 375),("tell ", 375), ("her\n", 375), ("that ", 375), ("you ", 375), ("lost ", 375), ("em ", 375)]
    },
    {
        "spawn_delay": 3000, 
        "x_offset": 300, 
        "phrases": [("'Cause ", 375),("you're ", 375),("scared\n ", 375), ("and ", 375), ("you're ", 375), ("not ", 375), ("talking", 375)]
    },
    {
        "spawn_delay": 3000, 
        "x_offset": -200, 
        "phrases": [("So ", 375),("you ", 375),("think\n ", 375), ("of ", 375), ("what ", 375), ("to ", 375), ("say", 375)]
    },
    {
        "spawn_delay": 3000, 
        "x_offset": 300, 
        "phrases": [("Then ", 375),("save ", 375),("it ", 375), ("for\n ", 375), ("another ", 375), ("day ", 375)]
    },
    {
        "spawn_delay": 3000, 
        "x_offset": -200, 
        "phrases": [("Cause ", 375),("you ", 375),("just\n ", 375), ("never ", 375), ("had ", 375), ("the ", 375), ("heart", 375)]
    },
    {
        "spawn_delay": 3000, 
        "x_offset": 300, 
        "phrases": [("Now ", 375),("they ", 375),("just ", 375), ("drift\n ", 375), ("further ", 375), ("apart ", 375)]
    },
    {
        "spawn_delay": 3000, 
        "x_offset": -200, 
        "phrases": [("From ", 375), ("youuu", 750)]  # 👈 Easily edit word-by-word delays here!
    }
]
# ==============================================================================

active_windows = []

class ProceduralLyricCard:
    def __init__(self, phrases, x_offset, master_root):
        self.root = ctk.CTkToplevel(master_root)
        self.root.overrideredirect(True)
        self.root.attributes("-topmost", True)
        
        # Transparent border workaround
        self.root.wm_attributes("-transparentcolor", "#1a1a1a")
        self.root.configure(fg_color="#1a1a1a")
        
        self.width = CONFIG["box_width"]
        self.height = CONFIG["box_height"]
        
        # Rounded frame set to corner_radius=15 to replicate video cards
        self.frame = ctk.CTkFrame(
            self.root, 
            width=self.width, 
            height=self.height, 
            corner_radius=15, 
            fg_color=CONFIG["bg_color"]
        )
        self.frame.pack_propagate(False)
        self.frame.pack(fill="both", expand=True)
        
        native_font = CTkFont(family="Arial", size=CONFIG["font_size"], weight="normal")
        
        # Placed text layout style: northwest-anchored, top-left spacing
        self.label = ctk.CTkLabel(
            self.frame, 
            text="", 
            font=native_font,
            text_color="black",
            justify="left",
            anchor="nw"
        )
        self.label.pack(fill="both", expand=True, padx=24, pady=24)
        
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        
        self.x = (screen_width // 2) - (self.width // 2) + x_offset
        self.y = screen_height - 50 + CONFIG["spawn_y_spacing"]
        
        self.root.geometry(f"{self.width}x{self.height}+{self.x}+{self.y}")
        
        # Process incremental phrases sequence 
        self.current_text = ""
        self.phrase_queue = phrases.copy()
        self.process_phrase_sequence()
        
        active_windows.append(self)

    def process_phrase_sequence(self):
        """Recursively updates the string elements on target delays"""
        if self.phrase_queue:
            next_phrase, next_delay = self.phrase_queue.pop(0)
            
            def append_text():
                self.current_text += next_phrase
                if self.root.winfo_exists():
                    self.label.configure(text=self.current_text)
                self.process_phrase_sequence()
                
            self.root.after(next_delay, append_text)


class AnimationEngine:
    def __init__(self):
        self.root = ctk.CTk()
        self.root.withdraw() 
        
        self.lyric_index = 0
        self.scroll_loop()
        self.schedule_next_spawn()
        self.root.mainloop()

    def scroll_loop(self):
        for card in list(active_windows):
            try:
                if card.root.winfo_exists():
                    card.y -= CONFIG["scroll_speed"] 
                    card.root.geometry(f"{card.width}x{card.height}+{card.x}+{card.y}")
                    
                    if card.y < -250:
                        card.root.destroy()
                        active_windows.remove(card)
            except Exception:
                if card in active_windows:
                    active_windows.remove(card)
                    
        self.root.after(16, self.scroll_loop)

    def schedule_next_spawn(self):
        if self.lyric_index < len(LYRIC_DATA):
            data = LYRIC_DATA[self.lyric_index]
            
            ProceduralLyricCard(
                phrases=data["phrases"], 
                x_offset=data["x_offset"], 
                master_root=self.root
            )
            
            self.lyric_index += 1
            if self.lyric_index < len(LYRIC_DATA):
                next_delay = LYRIC_DATA[self.lyric_index]["spawn_delay"]
                self.root.after(next_delay, self.schedule_next_spawn)


if __name__ == "__main__":
    print("Core lyric layout engine compiled successfully.")
    AnimationEngine()