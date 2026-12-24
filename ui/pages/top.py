import tkinter as tk
from tkinter import ttk

from services import activity_service, project_service

class TopPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        for i in range(6):
            self.grid_columnconfigure(i, weight=1, uniform="a")
        for j in range(7):
            self.grid_rowconfigure(j, weight=0)

        # ページタイトル
        title_label = ttk.Label(self, text="TOP", font=("Helvetica", 16))
        title_label.grid(row=0, column=0, padx=5, pady=10, sticky="nsew")

        # 遷移ボタン
        nav_task_setup = ttk.Button(self, text="進捗記録", command=lambda: controller.show_frame("LogProgressPage"))
        nav_task_setup.grid(row=0, column=1, padx=5, pady=5, sticky="nsew")

        # 遷移ボタン
        nav_task_setup = ttk.Button(self, text="課題登録", command=lambda: controller.show_frame("TaskSetupPage"))
        nav_task_setup.grid(row=0, column=2, padx=5, pady=5, sticky="nsew")

        # 遷移ボタン
        nav_progress_overview = ttk.Button(self, text="進捗確認", command=lambda: controller.show_frame("ProgressOverviewPage"))
        nav_progress_overview.grid(row=0, column=3, padx=5, pady=5, sticky="nsew")

        # 遷移ボタン
        nav_dictionary = ttk.Button(self, text="辞書", command=lambda: controller.show_frame("DictionaryPage"))
        nav_dictionary.grid(row=0, column=4, padx=5, pady=5, sticky="nsew")
        
        # 遷移ボタン
        nav_wordbook = ttk.Button(self, text="単語帳", command=lambda: controller.show_frame("WordbookMeaningPage"))
        nav_wordbook.grid(row=0, column=5, padx=5, pady=5, sticky="nsew")   
        
        self.total_label = ttk.Label(self, font=("Helvetica", 13), justify="left")
        self.total_label.grid(row=1, column=0, columnspan=6, padx=10, pady=10, sticky="w")

        self.github_button = ttk.Button(self, text="GitHub連携", command=self.on_github_sync)
        self.github_button.grid(row=2, column=0, columnspan=2, padx=10, pady=10, sticky="w")

        self.after(0, self.set_default_task)

    # 画面表示時の再取得
    def refresh(self):
        progress, commits, additions, deletions = activity_service.get_weekly_activity()
        self.total_label.config(text=(
            f"直近7日間　学習量：{progress}　コミット数：{commits}\n"
            f"追加：{additions}行　削除：{deletions}行"))
    
    # 初期表示
    def set_default_task(self):
        self.refresh()

    def on_github_sync(self):
        project_service.sync_github_commits()
        self.refresh()
