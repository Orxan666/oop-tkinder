import tkinter as tk
from tkinter import messagebox, scrolledtext
from backend import Weapon, MachineGun, Sniper, Soldier


class BattleSimulatorUI:
    def __init__(self, root):
        self.root = root
        self.root.title("⚔️ Battle Simulator - OOP Edition")
        self.root.geometry("900x700")
        self.root.configure(bg="#1a1a2e")
        self.root.resizable(False, False)
        
        # Colors
        self.colors = {
            'bg': '#1a1a2e',
            'card': '#16213e',
            'accent': '#e94560',
            'success': '#0f3460',
            'text': '#eaeaea',
            'secondary': '#533483'
        }
        
        self.soldiers = []
        self.current_turn = 0
        
        self.create_widgets()
        
    def create_widgets(self):
        # Main container
        main_frame = tk.Frame(self.root, bg=self.colors['bg'])
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Title
        title = tk.Label(main_frame, text="⚔️ BATTLE SIMULATOR", 
                        bg=self.colors['bg'], fg=self.colors['accent'],
                        font=('Helvetica', 24, 'bold'))
        title.pack(pady=(0, 20))
        
        # Content frame (2 columns)
        content_frame = tk.Frame(main_frame, bg=self.colors['bg'])
        content_frame.pack(fill=tk.BOTH, expand=True)
        content_frame.grid_columnconfigure(0, weight=1)
        content_frame.grid_columnconfigure(1, weight=1)
        
        # LEFT: Setup Panel
        self.setup_panel = self.create_setup_panel(content_frame)
        self.setup_panel.grid(row=0, column=0, sticky="nsew", padx=(0, 10))
        
        # RIGHT: Battle Panel (initially hidden)
        self.battle_panel = self.create_battle_panel(content_frame)
        self.battle_panel.grid(row=0, column=1, sticky="nsew", padx=(10, 0))
        self.battle_panel.grid_remove()
        
    def create_setup_panel(self, parent):
        frame = tk.Frame(parent, bg=self.colors['card'], bd=2, relief=tk.RIDGE)
        frame.grid_columnconfigure(0, weight=1)
        
        # Header
        header = tk.Label(frame, text="🎮 SOLDIER SETUP", 
                         bg=self.colors['card'], fg=self.colors['accent'],
                         font=('Helvetica', 16, 'bold'), pady=15)
        header.grid(row=0, column=0, sticky="ew", padx=15)
        
        # Separator
        sep = tk.Frame(frame, height=2, bg=self.colors['accent'])
        sep.grid(row=1, column=0, sticky="ew", padx=15, pady=(0, 15))
        
        # Soldier 1
        self.create_soldier_form(frame, "Soldier 1", 2, 'soldier1')
        
        # Separator
        sep2 = tk.Frame(frame, height=1, bg=self.colors['secondary'])
        sep2.grid(row=3, column=0, sticky="ew", padx=15, pady=15)
        
        # Soldier 2
        self.create_soldier_form(frame, "Soldier 2", 4, 'soldier2')
        
        # Start Button
        start_btn = tk.Button(frame, text="🚀 START BATTLE", 
                             bg=self.colors['accent'], fg='white',
                             font=('Helvetica', 14, 'bold'),
                             bd=0, padx=20, pady=12, cursor="hand2",
                             command=self.start_battle)
        start_btn.grid(row=5, column=0, pady=20, padx=15, sticky="ew")
        start_btn.bind('<Enter>', lambda e: start_btn.config(bg='#ff6b6b'))
        start_btn.bind('<Leave>', lambda e: start_btn.config(bg=self.colors['accent']))
        
        return frame
    
    def create_soldier_form(self, parent, title, row, prefix):
        container = tk.Frame(parent, bg=self.colors['card'])
        container.grid(row=row, column=0, sticky="ew", padx=15, pady=5)
        
        # Title
        lbl = tk.Label(container, text=title, 
                      bg=self.colors['card'], fg=self.colors['text'],
                      font=('Helvetica', 13, 'bold'), anchor='w')
        lbl.pack(fill=tk.X, pady=(0, 10))
        
        # Name input
        name_frame = tk.Frame(container, bg=self.colors['card'])
        name_frame.pack(fill=tk.X, pady=5)
        
        tk.Label(name_frame, text="Name:", 
                bg=self.colors['card'], fg='#888',
                font=('Helvetica', 11), width=8, anchor='w').pack(side=tk.LEFT)
        
        name_entry = tk.Entry(name_frame, bg=self.colors['bg'], fg='white',
                             font=('Helvetica', 11), bd=1, relief=tk.FLAT,
                             insertbackground='white')
        name_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(10, 0))
        setattr(self, f'{prefix}_name', name_entry)
        
        # Weapon selection
        weapon_frame = tk.Frame(container, bg=self.colors['card'])
        weapon_frame.pack(fill=tk.X, pady=10)
        
        tk.Label(weapon_frame, text="Weapon:", 
                bg=self.colors['card'], fg='#888',
                font=('Helvetica', 11), width=8, anchor='w').pack(side=tk.LEFT)
        
        weapon_var = tk.StringVar(value="M416")
        setattr(self, f'{prefix}_weapon', weapon_var)
        
        for weapon, color in [("M416", '#0f3460'), ("AWM", '#533483')]:
            rb = tk.Radiobutton(weapon_frame, 
                               text=f"{weapon} ({30 if weapon=='M416' else 5} bullets, {20 if weapon=='M416' else 40} power)",
                               variable=weapon_var, value=weapon,
                               bg=self.colors['card'], fg='white',
                               selectcolor=color, font=('Helvetica', 10),
                               activebackground=self.colors['card'])
            rb.pack(side=tk.LEFT, padx=10)
    
    def create_battle_panel(self, parent):
        frame = tk.Frame(parent, bg=self.colors['card'], bd=2, relief=tk.RIDGE)
        frame.grid_columnconfigure(0, weight=1)
        frame.grid_rowconfigure(2, weight=1)
        
        # Header
        self.battle_header = tk.Label(frame, text="⚔️ BATTLE IN PROGRESS", 
                                     bg=self.colors['card'], fg=self.colors['accent'],
                                     font=('Helvetica', 16, 'bold'), pady=15)
        self.battle_header.grid(row=0, column=0, sticky="ew", padx=15)
        
        # Stats frame
        stats_frame = tk.Frame(frame, bg=self.colors['card'])
        stats_frame.grid(row=1, column=0, sticky="ew", padx=15, pady=10)
        stats_frame.grid_columnconfigure(0, weight=1)
        stats_frame.grid_columnconfigure(1, weight=1)
        stats_frame.grid_columnconfigure(2, weight=1)
        
        # Soldier 1 stats
        self.s1_stats = self.create_soldier_card(stats_frame, 0, 0)
        # VS
        vs_lbl = tk.Label(stats_frame, text="VS", 
                         bg=self.colors['card'], fg=self.colors['accent'],
                         font=('Helvetica', 20, 'bold'))
        vs_lbl.grid(row=0, column=1, padx=20)
        # Soldier 2 stats
        self.s2_stats = self.create_soldier_card(stats_frame, 0, 2)
        
        # Battle log
        log_frame = tk.Frame(frame, bg=self.colors['card'])
        log_frame.grid(row=2, column=0, sticky="nsew", padx=15, pady=10)
        
        tk.Label(log_frame, text="📜 Battle Log", 
                bg=self.colors['card'], fg='#888',
                font=('Helvetica', 11, 'bold'), anchor='w').pack(fill=tk.X, pady=(0, 5))
        
        self.log_text = scrolledtext.ScrolledText(
            log_frame, bg=self.colors['bg'], fg='#00ff88',
            font=('Consolas', 10), height=12, wrap=tk.WORD,
            bd=1, relief=tk.FLAT, padx=10, pady=10,
            state=tk.DISABLED
        )
        self.log_text.pack(fill=tk.BOTH, expand=True)
        
        # Control buttons
        btn_frame = tk.Frame(frame, bg=self.colors['card'])
        btn_frame.grid(row=3, column=0, sticky="ew", padx=15, pady=15)
        
        self.fire_btn = tk.Button(btn_frame, text="🔥 FIRE!", 
                                 bg=self.colors['accent'], fg='white',
                                 font=('Helvetica', 14, 'bold'),
                                 bd=0, padx=30, pady=12, cursor="hand2",
                                 command=self.fire_action)
        self.fire_btn.pack(side=tk.LEFT, fill=tk.X, expand=True)
        self.fire_btn.bind('<Enter>', lambda e: self.fire_btn.config(bg='#ff6b6b'))
        self.fire_btn.bind('<Leave>', lambda e: self.fire_btn.config(bg=self.colors['accent']))
        
        self.reset_btn = tk.Button(btn_frame, text="🔄 New Battle", 
                                  bg=self.colors['success'], fg='white',
                                  font=('Helvetica', 12),
                                  bd=0, padx=20, pady=12, cursor="hand2",
                                  command=self.reset_battle)
        self.reset_btn.pack(side=tk.RIGHT, padx=(15, 0))
        
        # Turn indicator
        self.turn_lbl = tk.Label(frame, text="", 
                                bg=self.colors['card'], fg='#ffd700',
                                font=('Helvetica', 12, 'bold'))
        self.turn_lbl.grid(row=4, column=0, pady=(0, 15))
        
        return frame
    
    def create_soldier_card(self, parent, row, col):
        card = tk.Frame(parent, bg=self.colors['success'], bd=1, relief=tk.FLAT)
        card.grid(row=row, column=col, sticky="nsew", padx=5, pady=5)
        
        name_lbl = tk.Label(card, text="Soldier", 
                           bg=self.colors['success'], fg='white',
                           font=('Helvetica', 14, 'bold'))
        name_lbl.pack(pady=(10, 5), padx=15)
        
        health_frame = tk.Frame(card, bg=self.colors['success'])
        health_frame.pack(fill=tk.X, padx=15, pady=5)
        
        tk.Label(health_frame, text="HP:", 
                bg=self.colors['success'], fg='#aaa',
                font=('Helvetica', 10)).pack(side=tk.LEFT)
        
        health_val = tk.Label(health_frame, text="100", 
                             bg=self.colors['success'], fg='#00ff88',
                             font=('Helvetica', 14, 'bold'))
        health_val.pack(side=tk.RIGHT)
        
        # Health bar
        health_bar_bg = tk.Frame(card, bg='#333', height=8)
        health_bar_bg.pack(fill=tk.X, padx=15, pady=5)
        
        health_bar = tk.Frame(health_bar_bg, bg='#00ff88', height=8)
        health_bar.place(x=0, y=0, relwidth=1.0)
        
        # Weapon info
        weapon_lbl = tk.Label(card, text="M416 | Bullets: 30", 
                             bg=self.colors['success'], fg='#aaa',
                             font=('Helvetica', 10))
        weapon_lbl.pack(pady=(5, 10), padx=15)
        
        return {
            'frame': card,
            'name': name_lbl,
            'health_val': health_val,
            'health_bar': health_bar,
            'weapon': weapon_lbl
        }
    
    def log(self, message, tag="normal"):
        self.log_text.config(state=tk.NORMAL)
        
        colors = {
            'hit': '#ff6b6b',
            'kill': '#e94560',
            'info': '#00d9ff',
            'win': '#ffd700',
            'normal': '#00ff88'
        }
        
        self.log_text.tag_config(tag, foreground=colors.get(tag, 'white'))
        self.log_text.insert(tk.END, message + "\n", tag)
        self.log_text.see(tk.END)
        self.log_text.config(state=tk.DISABLED)
    
    def start_battle(self):
        # Validate inputs
        s1_name = self.soldier1_name.get().strip()
        s2_name = self.soldier2_name.get().strip()
        
        if not s1_name or not s2_name:
            messagebox.showerror("Error", "Please enter names for both soldiers!")
            return
        
        # Create soldiers
        w1 = MachineGun() if self.soldier1_weapon.get() == "M416" else Sniper()
        w2 = MachineGun() if self.soldier2_weapon.get() == "M416" else Sniper()
        
        self.soldiers = [
            Soldier(s1_name, w1),
            Soldier(s2_name, w2)
        ]
        
        self.current_turn = 0
        
        # Switch panels
        self.setup_panel.grid_remove()
        self.battle_panel.grid()
        
        # Update UI
        self.update_stats()
        self.log(f"⚔️ BATTLE STARTED: {s1_name} vs {s2_name}", "info")
        self.log(f"🎯 {s1_name} equipped with {w1.name} (Power: {w1.power})", "info")
        self.log(f"🎯 {s2_name} equipped with {w2.name} (Power: {w2.power})", "info")
        self.log("-" * 40, "normal")
        self.update_turn_indicator()
    
    def update_stats(self):
        cards = [self.s1_stats, self.s2_stats]
        
        for i, (soldier, card) in enumerate(zip(self.soldiers, cards)):
            # Update name
            card['name'].config(text=soldier.name)
            
            # Update health
            health_pct = max(0, soldier.health / soldier.max_health)
            card['health_val'].config(text=f"{max(0, soldier.health)}")
            card['health_bar'].place_configure(relwidth=health_pct)
            
            # Color based on health
            if health_pct > 0.6:
                bar_color = '#00ff88'
                text_color = '#00ff88'
            elif health_pct > 0.3:
                bar_color = '#ffd700'
                text_color = '#ffd700'
            else:
                bar_color = '#e94560'
                text_color = '#e94560'
            
            card['health_bar'].config(bg=bar_color)
            card['health_val'].config(fg=text_color)
            
            # Update weapon info
            weapon = soldier.weapon
            card['weapon'].config(
                text=f"{weapon.name} | Bullets: {weapon.bullet_count} | Power: {weapon.power}"
            )
    
    def update_turn_indicator(self):
        if all(s.is_alive() for s in self.soldiers):
            attacker = self.soldiers[self.current_turn]
            target = self.soldiers[1 - self.current_turn]
            self.turn_lbl.config(
                text=f"🎯 {attacker.name}'s turn to fire at {target.name}!"
            )
            self.fire_btn.config(state=tk.NORMAL)
        else:
            winner = next((s for s in self.soldiers if s.is_alive()), None)
            if winner:
                self.turn_lbl.config(text=f"🏆 {winner.name} WINS THE BATTLE!")
                self.battle_header.config(text="🎉 BATTLE COMPLETED")
                self.log("=" * 40, "win")
                self.log(f"🏆 {winner.name} IS VICTORIOUS!", "win")
                self.log("=" * 40, "win")
            else:
                self.turn_lbl.config(text="💀 Both soldiers eliminated!")
            self.fire_btn.config(state=tk.DISABLED)
    
    def fire_action(self):
        attacker = self.soldiers[self.current_turn]
        target = self.soldiers[1 - self.current_turn]
        
        if attacker.weapon.bullet_count <= 0:
            self.log(f"⚠️ {attacker.name} has no bullets left!", "info")
            self.current_turn = 1 - self.current_turn
            self.update_turn_indicator()
            return
        
        # Execute fire
        old_health = target.health
        success = attacker.fire(target)
        
        if success:
            damage = old_health - target.health
            self.log(f"🔥 {attacker.name} fires {attacker.weapon.name} at {target.name}!")
            self.log(f"💥 Hit! {target.name} takes {damage} damage! (HP: {max(0, target.health)})", "hit")
            
            if not target.is_alive():
                self.log(f"💀 {target.name} has been eliminated!", "kill")
        
        self.update_stats()
        
        if not target.is_alive():
            self.update_turn_indicator()
            return
        
        # Switch turn
        self.current_turn = 1 - self.current_turn
        self.update_turn_indicator()
    
    def reset_battle(self):
        self.battle_panel.grid_remove()
        self.setup_panel.grid()
        self.battle_header.config(text="⚔️ BATTLE IN PROGRESS")
        self.log_text.config(state=tk.NORMAL)
        self.log_text.delete(1.0, tk.END)
        self.log_text.config(state=tk.DISABLED)
        self.soldiers = []
        self.soldier1_name.delete(0, tk.END)
        self.soldier2_name.delete(0, tk.END)


if __name__ == "__main__":
    root = tk.Tk()
    app = BattleSimulatorUI(root)
    root.mainloop()