import tkinter as tk
import keyboard 


class snipOverlay:
    def __init__(self):
        self.root = tk.Tk()
        self.root.withdraw()
        self.rect = None
        self.overlay = None
        self.start_x = None
        self.start_y = None
        self.canvas = None
    
    def create_overlay(self):
        self.overlay = tk.Toplevel(self.root)
        self.overlay.attributes("-fullscreen",True)
        self.overlay.attributes("-alpha",0.3)
        self.overlay.configure(background="black")
        self.overlay.attributes("-topmost",True)
        self.overlay.overrideredirect(True)

        self.canvas = tk.Canvas(self.overlay,cursor ="cross", bg ="black", highlightthickness=0)
        self.canvas.pack(fill=tk.BOTH, expand = True)

        self.canvas.bind("<ButtonPress-1>", self.on_press)
        self.canvas.bind("<B1-Motion>", self.on_drag)
        self.canvas.bind("<ButtonRelease-1>", self.on_release)
        self.canvas.bind("<Escape>", lambda e: self.close_overlay())

    def on_press(self, event):
        self.start_x = event.x
        self.start_y = event.y
        

    def on_drag(self, event):
        if self.rect is None:
            self.rect = self.canvas.create_rectangle(
                self.start_x, 
                self.start_y,
                event.x,
                event.y,
                outline = "white",
                width=2
                )
        else:
            self.canvas.coords(
                self.rect,
                self.start_x,
                self.start_y,
                event.x,
                event.y
                )


    def on_release(self,event):
        x1 = min(self.start_x, event.x)
        y1 = min(self.start_y, event.y)
        y2 = max(self.start_y, event.y)
        x2 = max(self.start_x, event.x)

        print(f'coordinates are ({x1},{y1}) to ({x2}, {y2})')
        self.close_overlay()

    def close_overlay(self):
        if self.overlay:
            self.overlay.destroy() 
            self.overlay = None
            self.rect = None

    def run(self):
        keyboard.add_hotkey("alt+shift+g", self.trigger_snip)
        self.root.mainloop()

    def trigger_snip(self):
        if not self.overlay:
            self.create_overlay()

if __name__ == "__main__":
    app = snipOverlay()
    app.run()