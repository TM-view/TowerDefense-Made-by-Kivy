from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.image import Image

class ColoredImage(Image):
    def __init__(self, **kwargs):
        super(ColoredImage, self).__init__(**kwargs)
        self.bind(size=self._update_rect, pos=self._update_rect)
        self.allow_stretch = True #บรรทัด11 กับ 12 ทำให้รูปติดกัน
        self.keep_ratio = False
        
    def _update_rect(self, instance, value):
        self.size = instance.size
        self.pos = instance.pos

class MyApp(App):
    def build(self):
        main_layout = BoxLayout(orientation='horizontal')

        left_layout = GridLayout(cols=10, rows=10)
        
        #row,col start at 0,0
        road = [(0,8),(1,1),(1,1),(1,2),(1,3),(1,4),(1,5),(1,6),(1,8),
                (2,1),(2,6),(2,7),(2,8),(3,1),(3,3),(3,4),(3,5),(4,1),
                (4,3),(4,5),(4,6),(4,7),(4,8),(4,9),(5,1),(6,2),(6,1),
                (6,3),(5,3),(5,9),(6,9),(7,9),(8,9),(8,8),(8,7),(7,7),
                (6,7),(6,6),(6,5),(7,5),(8,5),(8,4),(8,3),(8,2),(8,1),
                (8,0)]

        for i in range(10):
            for j in range(10):
                if (i,j) in road :
                    left_layout.add_widget(ColoredImage(source='road.jpg'))
                else :
                    left_layout.add_widget(ColoredImage(source='grass.png')) 
        
        right_layout = BoxLayout(orientation='vertical', size_hint_x=0.5) 

        upper_right_layout = BoxLayout(orientation='horizontal', size_hint=(1, 0.5))
        lower_right_layout = BoxLayout(orientation='horizontal', size_hint=(1, 0.5))

        upper_right_layout.add_widget(Label(text="Status Game"))
        lower_right_layout.add_widget(Label(text="Unknow"))

        right_layout.add_widget(upper_right_layout)
        right_layout.add_widget(lower_right_layout)

        main_layout.add_widget(left_layout)
        main_layout.add_widget(right_layout)

        return main_layout

if __name__ == '__main__':
    MyApp().run()
