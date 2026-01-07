from tkinter import *
from tkinter import messagebox
import instaloader
from urllib.request import urlopen
from PIL import ImageTk, Image
import io

def get_image():
    user = input.get().strip()

    if user == "":
        messagebox.showwarning("Warning", "Username is empty")
        return

    try:
        loader = instaloader.Instaloader()
        profile = instaloader.Profile.from_username(loader.context, user)

        response = urlopen(profile.get_profile_pic_url())
        data = response.read()
        response.close()

        img = Image.open(io.BytesIO(data))
        img = img.resize((300, 300))
        pic = ImageTk.PhotoImage(img)

        lable.config(image=pic, text="")
        lable.image = pic
        lable.pack()

    except instaloader.exceptions.ProfileNotExistsException:
        messagebox.showerror("Error", "Username not found")
    except instaloader.exceptions.PrivateProfileNotFollowedException:
        messagebox.showerror("Error", "This profile is private")
    except Exception as x:
        messagebox.showerror("Error", f"Unexpected error:\n{x}")

# --- GUI ---
window = Tk()
window.geometry("600x600")
window.minsize(300, 300)
window.maxsize(770, 770)
window.title("Download Profile")

Label(window, text="Download Instagram Profile").pack()

input = Entry(window, width=35)
input.pack()

button = Button(window, text="Start Download", command=get_image)
button.pack()

lable = Label(window)
lable.pack()

window.mainloop()
