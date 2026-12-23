from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.gridlayout import GridLayout
from kivy.uix.popup import Popup
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.core.window import Window
Window.clearcolor=(0.95,0.95,0.95,1)
GREEN=(0,0.65,0.25,1)
def gb(t,s=22):
    return Button(text=t,font_size=s,background_color=GREEN,background_normal='')
class LoginScreen(Screen):
    def __init__(self,**k):
        super().__init__(**k)
        l=BoxLayout(orientation='vertical',padding=30,spacing=20)
        l.add_widget(Label(text='My Wallet',font_size=45,color=GREEN,bold=True))
        l.add_widget(Label(text='Apna 4 digit PIN dalo',font_size=25,color=(0,0,0,1)))
        self.pin=TextInput(hint_text='PIN',password=True,font_size=35,halign='center',input_filter='int',multiline=False)
        l.add_widget(self.pin)
        b=gb('Login',30)
        b.bind(on_press=self.check)
        l.add_widget(b)
        self.add_widget(l)
    def check(self,i):
        if self.pin.text=='1234':
            self.manager.current='wallet'
        else:
            Popup(title='Error',content=Label(text='PIN ghalat hai'),size_hint=(0.8,0.4)).open()
class WalletScreen(Screen):
    def __init__(self,**k):
        super().__init__(**k)
        self.balance=5000
        self.history=[]
        l=BoxLayout(orientation='vertical',padding=20,spacing=12)
        l.add_widget(Label(text='Assalam-o-Alaikum!',font_size=32,color=GREEN,bold=True,size_hint=(1,0.1)))
        self.bl=Label(text='Balance: Rs. 5000',font_size=30,color=(0,0,0,1),size_hint=(1,0.1))
        l.add_widget(self.bl)
        self.num=TextInput(hint_text='Mobile Number',font_size=24,size_hint=(1,0.1),input_filter='int')
        l.add_widget(self.num)
        self.amt=TextInput(hint_text='Amount',font_size=24,size_hint=(1,0.1),input_filter='int')
        l.add_widget(self.amt)
        g=GridLayout(cols=2,spacing=10,size_hint=(1,0.25))
        for t in ['Send Money','Mobile Load','Bill Payment','Add Money']:
            b=gb(t)
            b.bind(on_press=self.press)
            g.add_widget(b)
        l.add_widget(g)
        self.hl=Label(text='Abhi koi transaction nahi',font_size=20,color=(0.3,0.3,0.3,1),size_hint=(1,0.2))
        l.add_widget(self.hl)
        b=Button(text='Logout',font_size=24,size_hint=(1,0.1),background_color=(0.8,0.2,0.2,1),background_normal='')
        b.bind(on_press=lambda x:setattr(self.manager,'current','login'))
        l.add_widget(b)
        self.add_widget(l)
    def pop(self,m):
        Popup(title='My Wallet',content=Label(text=m),size_hint=(0.8,0.4)).open()
    def press(self,i):
        if i.text=='Bill Payment':
            self.pop('Ye feature jald aa raha hai')
            return
        if not self.amt.text:
            self.pop('Pehle Amount likho')
            return
        a=int(self.amt.text)
        if i.text=='Add Money':
            self.balance+=a
            self.history.insert(0,f'+ Rs. {a} Add kiye')
        else:
            if not self.num.text:
                self.pop('Pehle Number likho')
                return
            if a>self.balance:
                self.pop('Balance kam hai')
                return
            self.balance-=a
            self.history.insert(0,f'- Rs. {a} {i.text} {self.num.text}')
        self.bl.text=f'Balance: Rs. {self.balance}'
        self.hl.text='\n'.join(self.history[:4])
        self.pop('Ho gaya')
class MyApp(App):
    def build(self):
        sm=ScreenManager()
        sm.add_widget(LoginScreen(name='login'))
        sm.add_widget(WalletScreen(name='wallet'))
        return sm
if __name__=='__main__':
    MyApp().run()
