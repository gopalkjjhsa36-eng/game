import random
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.core.window import Window
from kivy.clock import Clock

# Light green background
Window.clearcolor = (0.83, 0.97, 0.83, 1)

class TicTacToeApp(App):
    def build(self):
        self.current_player = "X"
        self.game_over = False
        self.vs_ai = True  # Default: Computer (AI) ke saath khelna
        self.buttons = [[None for _ in range(3)] for _ in range(3)]

        main_layout = BoxLayout(orientation="vertical", padding=20, spacing=12)

        # Top Mode Switch Button (vs Computer / 2 Players)
        self.mode_btn = Button(
            text="Mode: vs Computer (AI)",
            font_size="18sp",
            bold=True,
            background_normal="",
            background_color=(0.15, 0.35, 0.55, 1),
            color=(1, 1, 1, 1),
            size_hint=(1, 0.1)
        )
        self.mode_btn.bind(on_press=self.toggle_mode)
        main_layout.add_widget(self.mode_btn)

        # Status Label
        self.status_label = Label(
            text="Aapki baari (X)",
            font_size="26sp",
            bold=True,
            color=(0.1, 0.3, 0.1, 1),
            size_hint=(1, 0.12)
        )
        main_layout.add_widget(self.status_label)

        # 3x3 Game Grid
        grid = GridLayout(cols=3, spacing=10, size_hint=(1, 0.65))
        for r in range(3):
            for c in range(3):
                btn = Button(
                    text="",
                    font_size="48sp",
                    bold=True,
                    background_normal="",
                    background_color=(1, 1, 1, 1),
                    color=(0, 0, 0, 1)
                )
                btn.bind(on_press=lambda instance, row=r, col=c: self.on_click(row, col))
                grid.add_widget(btn)
                self.buttons[r][c] = btn

        main_layout.add_widget(grid)

        # Restart Button
        restart_btn = Button(
            text="Restart Match",
            font_size="22sp",
            bold=True,
            background_normal="",
            background_color=(0.18, 0.49, 0.2, 1),
            color=(1, 1, 1, 1),
            size_hint=(1, 0.13)
        )
        restart_btn.bind(on_press=self.reset_game)
        main_layout.add_widget(restart_btn)

        return main_layout

    def toggle_mode(self, instance):
        self.vs_ai = not self.vs_ai
        if self.vs_ai:
            self.mode_btn.text = "Mode: vs Computer (AI)"
        else:
            self.mode_btn.text = "Mode: 2 Players"
        self.reset_game(None)

    def on_click(self, r, c):
        # Agar game khatam hai, box bhara hai, ya AI ki baari hai to click rokein
        if self.game_over or self.buttons[r][c].text != "":
            return
        if self.vs_ai and self.current_player == "O":
            return

        self.make_move(r, c, self.current_player)

        # Agar AI mode on hai aur game chalu hai to 0.4 sec baad AI chalega
        if self.vs_ai and not self.game_over and self.current_player == "O":
            self.status_label.text = "Computer soch raha hai..."
            Clock.schedule_once(self.ai_turn, 0.4)

    def make_move(self, r, c, player):
        btn = self.buttons[r][c]
        btn.text = player
        btn.color = (0.12, 0.53, 0.9, 1) if player == "X" else (0.9, 0.22, 0.21, 1)

        if self.check_winner():
            if self.vs_ai:
                self.status_label.text = "Aap Jeet Gaye!" if player == "X" else "Computer Jeet Gaya!"
            else:
                self.status_label.text = f"Player {player} Jeet Gaya!"
            self.game_over = True
        elif self.check_draw():
            self.status_label.text = "Match Draw Ho Gaya!"
            self.game_over = True
        else:
            self.current_player = "O" if player == "X" else "X"
            if self.vs_ai:
                self.status_label.text = "Aapki baari (X)" if self.current_player == "X" else "Computer ki baari (O)"
            else:
                self.status_label.text = f"Player {self.current_player} ki baari"

    def ai_turn(self, dt):
        if self.game_over:
            return

        move = self.get_best_ai_move()
        if move:
            self.make_move(move[0], move[1], "O")

    def get_best_ai_move(self):
        empty_cells = [(r, c) for r in range(3) for c in range(3) if self.buttons[r][c].text == ""]
        if not empty_cells:
            return None

        # 1. Check karein kya AI (O) jeet sakta hai
        for r, c in empty_cells:
            self.buttons[r][c].text = "O"
            if self.check_winner():
                self.buttons[r][c].text = ""
                return (r, c)
            self.buttons[r][c].text = ""

        # 2. Check karein kya Player (X) jeetne wala hai (use block karein)
        for r, c in empty_cells:
            self.buttons[r][c].text = "X"
            if self.check_winner():
                self.buttons[r][c].text = ""
                return (r, c)
            self.buttons[r][c].text = ""

        # 3. Center khali ho to lein
        if (1, 1) in empty_cells:
            return (1, 1)

        # 4. Corners mein se koi ek chunein
        corners = [pos for pos in [(0, 0), (0, 2), (2, 0), (2, 2)] if pos in empty_cells]
        if corners:
            return random.choice(corners)

        # 5. Bachi hui koi bhi khali jagah
        return random.choice(empty_cells)

    def check_winner(self):
        for i in range(3):
            if self.buttons[i][0].text == self.buttons[i][1].text == self.buttons[i][2].text != "":
                return True
            if self.buttons[0][i].text == self.buttons[1][i].text == self.buttons[2][i].text != "":
                return True
        if self.buttons[0][0].text == self.buttons[1][1].text == self.buttons[2][2].text != "":
            return True
        if self.buttons[0][2].text == self.buttons[1][1].text == self.buttons[2][0].text != "":
            return True
        return False

    def check_draw(self):
        return all(self.buttons[r][c].text != "" for r in range(3) for c in range(3))

    def reset_game(self, instance):
        Clock.unschedule(self.ai_turn)
        self.current_player = "X"
        self.game_over = False
        self.status_label.text = "Aapki baari (X)" if self.vs_ai else "Player X ki baari"
        for r in range(3):
            for c in range(3):
                self.buttons[r][c].text = ""

if __name__ == "__main__":
    TicTacToeApp().run()