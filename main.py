import customtkinter as ctk
import rotatescreen
import sys
import os

class ScreenRotatorApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Screen Rotator")
        self.geometry("340x450")
        self.resizable(False, False)
        
        # Set appearance
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        # Get primary display
        try:
            self.screen = rotatescreen.get_primary_display()
        except Exception as e:
            print(f"Error getting screen: {e}")
            self.screen = None

        # Main Frame
        self.main_frame = ctk.CTkFrame(self, corner_radius=15)
        self.main_frame.pack(pady=20, padx=20, fill="both", expand=True)

        # UI Components
        self.label = ctk.CTkLabel(self.main_frame, text="Screen Rotator", font=("Inter", 24, "bold"))
        self.label.pack(pady=(30, 20))

        self.desc_label = ctk.CTkLabel(self.main_frame, text="Select Orientation", font=("Inter", 14), text_color="gray")
        self.desc_label.pack(pady=(0, 20))

        # Buttons
        self.create_button("Landscape (0°)", 0)
        self.create_button("Portrait (90°)", 90)
        self.create_button("Landscape Flipped (180°)", 180)
        self.create_button("Portrait Flipped (270°)", 270)

        self.status_label = ctk.CTkLabel(self.main_frame, text="Ready", font=("Inter", 12))
        self.status_label.pack(side="bottom", pady=20)

        # Always on top
        self.attributes("-topmost", True)

    def create_button(self, text, angle):
        btn = ctk.CTkButton(
            self.main_frame, 
            text=text, 
            command=lambda: self.rotate(angle),
            height=45,
            corner_radius=10,
            font=("Inter", 13, "bold")
        )
        btn.pack(pady=8, padx=40, fill="x")

    def rotate(self, angle):
        if not self.screen:
            self.status_label.configure(text="Error: No display found", text_color="#ff5555")
            return
        
        try:
            self.screen.rotate_to(angle)
            self.status_label.configure(text=f"Success: {angle}°", text_color="#50fa7b")
        except Exception as e:
            self.status_label.configure(text=f"Error: {str(e)[:30]}", text_color="#ff5555")

if __name__ == "__main__":
    app = ScreenRotatorApp()
    app.mainloop()
