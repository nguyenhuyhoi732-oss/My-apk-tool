from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.core.window import Window
from kivy.clock import Clock

Window.clearcolor = (0.08, 0.08, 0.08, 1)

class HToolApp(App):
    def build(self):
        self.running = False
        self.done = 0
        
        layout = BoxLayout(orientation='vertical', padding=15, spacing=10)
        
        self.lbl_title = Label(text="⚡ AI AUTO TOOL PRO", font_size='20sp', bold=True, color=(1, 0.84, 0, 1), size_hint=(1, 0.2))
        self.lbl_status = Label(text="Trạng thái: Sẵn sàng hoạt động", font_size='16sp', color=(0, 1, 0.5, 1), size_hint=(1, 0.3))
        self.lbl_count = Label(text="Done: 0  |  Errors: 0", font_size='18sp', bold=True, size_hint=(1, 0.2))
        
        btn_box = BoxLayout(spacing=10, size_hint=(1, 0.3))
        self.btn_toggle = Button(text="▶ BẮT ĐẦU CHẠY", background_color=(0, 0.8, 0.3, 1), font_size='16sp', bold=True)
        self.btn_toggle.bind(on_press=self.toggle_run)
        
        btn_box.add_widget(self.btn_toggle)
        layout.add_widget(self.lbl_title)
        layout.add_widget(self.lbl_status)
        layout.add_widget(self.lbl_count)
        layout.add_widget(btn_box)
        return layout

    def toggle_run(self, instance):
        self.running = not self.running
        if self.running:
            self.btn_toggle.text = "■ DỪNG LẠI"
            self.btn_toggle.background_color = (0.9, 0.2, 0.2, 1)
            self.lbl_status.text = "Trạng thái: Đang chạy tự động..."
            Clock.schedule_interval(self.run_task, 3)
        else:
            self.btn_toggle.text = "▶ BẮT ĐẦU CHẠY"
            self.btn_toggle.background_color = (0, 0.8, 0.3, 1)
            self.lbl_status.text = "Trạng thái: Đã tạm dừng"
            Clock.unschedule(self.run_task)

    def run_task(self, dt):
        self.done += 1
        self.lbl_count.text = f"Done: {self.done}  |  Errors: 0"
        self.lbl_status.text = f"Trạng thái: Đã hoàn thành chu kỳ #{self.done}"

if __name__ == '__main__':
    HToolApp().run()
