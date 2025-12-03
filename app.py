# app.py
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from PIL import Image, ImageTk
import numpy as np
import cv2
import webbrowser

# ============================
# IMPORT OPERATIONS
# ============================
from operations.basic_operation import (
    OperasiNegatifRGB, OperasiNegatifGray, OperasiGrayscale
)

from operations.boolean_ops import (
    boolean_and, boolean_or, boolean_xor, boolean_not
)


from operations.aritmatika import (
    tambah_skalar, kurang_skalar, kali_skalar, bagi_skalar
)

from operations.geometri import (
    translate, rotate, scale_img, flip_h, flip_v, crop_img
)

from operations.sharpening import (
    laplacian, unsharp_mask, high_boost
)


from operations.filtering import (
    mean_filter, median_filter, gaussian_filter
)

from operations.enhancement import (
    brightness, contrast, hist_eq
)

from operations.thresholding import (
    global_threshold, adaptive_threshold, otsu
)

from operations.edge_detection import (
    sobel_x, sobel_y, sobel_combined, prewitt, canny
)




class ImageProcessingApp:

    # ==========================================
    # INIT
    # ==========================================
    def __init__(self, root):
        self.root = root
        self.root.title("Aplikasi Pengelola Citra")
        self.root.geometry("1020x650")

        self.image = None        # PIL Image
        self.image_np = None     # numpy (operasi)
        self.result_np = None

        self.image2 = None
        self.image2_np = None


        self.current_op = None   # nama operasi

        self.build_ui()



    # ==========================================
    # UI UTAMA
    # ==========================================
    def build_ui(self):

        # ==========================
        # FRAME ATAS (TAB OPERASI)
        # ==========================
        tab_frame = ttk.Frame(self.root)
        tab_frame.pack(fill="x", padx=10, pady=8)

        self.tabs = ttk.Notebook(tab_frame)
        self.tabs.pack(fill="x")

        # dictionary untuk menyimpan frame tab
        self.op_tabs = {}

        # daftar semua kategori operasi
        categories = {
            "Basic": [
                "Negatif RGB",
                "Negatif Grayscale",
                "Grayscale"
            ],
            "Boolean Operations": [
                "AND",
                "OR",
                "XOR",
                "NOT"
            ],

            "Aritmatika": [
                "Tambah Skalar",
                "Kurang Skalar",
                "Kali Skalar",
                "Bagi Skalar"
            ],
            "Geometri": [
                "Translate",
                "Rotate",
                "Scale",
                "Flip Horizontal",
                "Flip Vertical",
                "Crop"
            ],

            "Sharpening": [
                "Laplacian",
                "Unsharp Mask",
                "High Boost"
            ],
            "Filtering": [
                "Mean Filter",
                "Gaussian Filter",
                "Median Filter"
            ],
            "Enhancement": [
                "Brightness",
                "Contrast",
                "Histogram Equalization"
            ],
            "Thresholding": [
                "Global Threshold",
                "Otsu",
                "Adaptive"
            ],
            "Edge Detection": [
                "Sobel X",
                "Sobel Y",
                "Sobel Combined",
                "Prewitt",
                "Canny"
            ],
            "About": []         # ini tab About
        }


        for cat, ops in categories.items():
            frame = ttk.Frame(self.tabs, padding=10)
            self.tabs.add(frame, text=cat)
            self.op_tabs[cat] = frame

            # about tidak butuh tombol operasi
            if cat == "About":
                continue

            # buat tombol operasi
            for op in ops:
                b = ttk.Button(frame, text=op, width=25,
                               command=lambda x=op: self.select_operation(x))
                b.pack(anchor="w", pady=2)


        # Event ketika tab berubah
        self.tabs.bind("<<NotebookTabChanged>>", self.on_tab_change)


        # ==========================
        # AREA TAMPILAN BEFORE / AFTER
        # ==========================
        # Frame utama untuk menampung gambar
        img_frame = ttk.Frame(self.root)
        img_frame.pack(fill="both", expand=True, padx=10, pady=10)

        # LEFT FRAME: Before 1 & Before 2
        left_frame = ttk.LabelFrame(img_frame, text="Before", padding=10)
        left_frame.pack(side="left", expand=True, fill="both", padx=5, pady=5)

        # Before 1
        self.before_label = ttk.Label(left_frame, text="Before 1")
        self.before_label.grid(row=0, column=0, padx=5, pady=5, sticky="nsew")

        # Before 2 (untuk operasi boolean/aritmatika)
        self.before2_label = ttk.Label(left_frame, text="Before 2")
        self.before2_label.grid(row=0, column=1, padx=5, pady=5, sticky="nsew")

        # Pastikan kolom menyesuaikan ukuran
        left_frame.columnconfigure(0, weight=1)
        left_frame.columnconfigure(1, weight=1)
        left_frame.rowconfigure(0, weight=1)

        # RIGHT FRAME: After
        right_frame = ttk.LabelFrame(img_frame, text="After", padding=10)
        right_frame.pack(side="right", expand=True, fill="both", padx=5, pady=5)

        self.after_label = ttk.Label(right_frame, text="After")
        self.after_label.pack(expand=True, fill="both")


        # ==========================
        # TOMBOL BAWAH
        # ==========================
        btn_frame = ttk.Frame(self.root)
        btn_frame.pack(fill="x", pady=10)

        # Simpan tombol ke atribut self agar bisa diakses
        self.load1_btn = ttk.Button(btn_frame, text="Load Image", command=self.load_image)
        self.load1_btn.pack(side="left", padx=5)

        self.load2_btn = ttk.Button(btn_frame, text="Load Image 2", command=self.load_image2)
        self.load2_btn.pack(side="left", padx=5)
        self.load2_btn['state'] = 'disabled'  # default nonaktif

        self.reset_btn = ttk.Button(btn_frame, text="Reset", command=self.reset_image)
        self.reset_btn.pack(side="left", padx=5)

        self.apply_btn = ttk.Button(btn_frame, text="Apply", command=self.apply_operation)
        self.apply_btn.pack(side="left", padx=5)

        self.save_btn = ttk.Button(btn_frame, text="Save Result", command=self.save_result)
        self.save_btn.pack(side="left", padx=5)




    # ================================================================
    # =============== FUNGSI ABOUT ===================================
    # ================================================================
    def on_tab_change(self, event):
        tab = event.widget.tab(event.widget.select())["text"]
        if tab == "About":
            self.show_about()


    def show_about(self):
        win = tk.Toplevel(self.root)
        win.title("About Developer")
        win.geometry("350x250")
        win.resizable(False, False)

        ttk.Label(win, text="Teknik Informatika 2023 :\n"
                            "\nAuzia Natasa\n"
                            "Dea Nabila Rachmadhani\n"
                            "Kurni Irfansah", font=("Arial", 11)).pack(pady=10)
        ttk.Label(win, text="Developed by: ADK", font=("Arial", 11)).pack()
        ttk.Label(win, text="Version: 1.0", font=("Arial", 11)).pack()
        ttk.Label(win, text="link :", font=("Arial", 11)).pack()

        url = "https://youtu.be/9xna8O5zqkU" 

        link_label = tk.Label(
            win,
            text=url,
            font=("Arial", 11, "underline"),
            fg="blue",
            cursor="hand2"
        )
        link_label.pack()

        # saat link diklik -> buka browser
        link_label.bind("<Button-1>", lambda e: webbrowser.open_new(url))

        ttk.Button(win, text="Close", command=win.destroy).pack(pady=15)



    # ================================================================
    # =============== OPERASI ========================================
    # ================================================================
    def select_operation(self, op_name):
        self.current_op = op_name
        messagebox.showinfo("Operation Selected", f"Operasi terpilih: {op_name}")

        if op_name in ("AND","OR","XOR","NOT",
               "Tambah Skalar","Kurang Skalar","Kali Skalar","Bagi Skalar"):
            self.load2_btn['state'] = 'normal'
        else:
            self.load2_btn['state'] = 'disabled'
            self.image2 = None
            self.image2_np = None
            self.before2_label.config(image='', text="Before 2")



    # ================================================================
    # LOAD IMAGE
    # ================================================================
    def load_image(self):
        path = filedialog.askopenfilename(filetypes=[("Image files", "*.png;*.jpg;*.jpeg")])
        if not path:
            return
        pil = Image.open(path).convert("RGB")
        self.image = pil
        self.image_np = np.array(pil).astype(np.uint8)   # RGB
        self.show_image(self.image, self.before_label)

       

    def load_image2(self):
        path = filedialog.askopenfilename(
            filetypes=[("Image files", "*.png;*.jpg;*.jpeg")]
        )
        if not path:
            return

        pil = Image.open(path).convert("RGB")  # <--- penting
        self.image2 = pil
        self.image2_np = np.array(pil).astype(np.uint8)

        self.show_image(self.image2, self.before2_label)



    def reset_image(self):
        if self.image is None:
            return
        self.result_np = None
        self.show_image(self.image, self.after_label)



    # ================================================================
    # APPLY OPERATION
    # ================================================================
    def apply_operation(self):
        if self.image_np is None:
            return

        if self.current_op is None:
            messagebox.showerror("Error", "Pilih operasi dulu.")
            return
        
        img1 = self.image_np.copy()

        if self.current_op in ("AND","OR","XOR","NOT",
                       "Tambah Skalar","Kurang Skalar","Kali Skalar","Bagi Skalar"):
            if not hasattr(self, 'image2_np') or self.image2_np is None:
                messagebox.showerror("Error", "Load Image 2 terlebih dahulu untuk operasi ini.")
                return
            img2 = self.image2_np.copy()
        else:
                img2 = None  # pastikan tidak ada akses ke image2_np

        # resize img2 supaya sama ukuran img1
        if img2 is not None and img1.shape != img2.shape:
            img2 = cv2.resize(img2, (img1.shape[1], img1.shape[0]))



        # === basic ===
        if self.current_op == "Negatif RGB":
            self.result_np = OperasiNegatifRGB(img1)
        elif self.current_op == "Negatif Grayscale":
            self.result_np = OperasiNegatifGray(img1)
        elif self.current_op == "Grayscale":
            self.result_np = OperasiGrayscale(img1)

        # === Boolean (2 input) ===
        elif self.current_op in ("AND", "OR", "XOR", "NOT"):
            if self.current_op != "NOT" and img2 is None:
                messagebox.showerror("Error", "Operasi ini membutuhkan gambar kedua.")
                return
            img1 = img1.astype(np.uint8)
            if img2 is not None:
                img2 = img2.astype(np.uint8)

            if self.current_op == "AND":
                self.result_np = cv2.bitwise_and(img1, img2)
            elif self.current_op == "OR":
                self.result_np = cv2.bitwise_or(img1, img2)
            elif self.current_op == "XOR":
                self.result_np = cv2.bitwise_xor(img1, img2)
            elif self.current_op == "NOT":
                self.result_np = cv2.bitwise_not(img1)

        # === Aritmatika (2 input) ===
        elif self.current_op in ("Tambah Skalar", "Kurang Skalar", "Kali Skalar", "Bagi Skalar"):
            if img2 is None:
                messagebox.showerror("Error", "Operasi ini membutuhkan gambar kedua.")
                return
            if self.current_op == "Tambah Skalar":
                self.result_np = cv2.add(img1, img2)
            elif self.current_op == "Kurang Skalar":
                self.result_np = cv2.subtract(img1, img2)
            elif self.current_op == "Kali Skalar":
                self.result_np = cv2.multiply(img1, img2)
            elif self.current_op == "Bagi Skalar":
                # hindari pembagian nol
                img2_safe = np.where(img2 == 0, 1, img2)
                self.result_np = cv2.divide(img1, img2_safe)

        # === geometri ===
        elif self.current_op == "Translate":
            self.result_np = translate(img1, 50, 50)
        elif self.current_op == "Rotate":
            self.result_np = rotate(img1, 30)
        elif self.current_op == "Scale":
            self.result_np = scale_img(img1, 1.5, 1.5)
        elif self.current_op == "Flip Horizontal":
            self.result_np = flip_h(img1)
        elif self.current_op == "Flip Vertical":
            self.result_np = flip_v(img1)
        elif self.current_op == "Crop":
            self.result_np = crop_img(img1, 50, 50, 200, 200)

        # === Sharpening ===
        elif self.current_op == "Laplacian":
            self.result_np = laplacian(img1)
        elif self.current_op == "Unsharp Mask":
            self.result_np = unsharp_mask(img1, kernel_size=5, amount=1.5)
        elif self.current_op == "High Boost":
            self.result_np = high_boost(img1, k=1.5)

        # === Filtering ===
        elif self.current_op == "Mean Filter":
            self.result_np = mean_filter(img1)
        elif self.current_op == "Gaussian Filter":
            self.result_np = gaussian_filter(img1)
        elif self.current_op == "Median Filter":
            self.result_np = median_filter(img1)

        # === Enhancement ===
        elif self.current_op == "Brightness":
            self.result_np = brightness(img1, 40)
        elif self.current_op == "Contrast":
            self.result_np = contrast(img1, 1.4)
        elif self.current_op == "Histogram Equalization":
            self.result_np = hist_eq(img1)

        # === Thresholding ===
        elif self.current_op == "Global Threshold":
            self.result_np = global_threshold(img1, 128)
        elif self.current_op == "Otsu":
            self.result_np = otsu(img1)
        elif self.current_op == "Adaptive":
            self.result_np = adaptive_threshold(img1)

        # === Edge Detection ===
        elif self.current_op == "Sobel X":
            self.result_np = sobel_x(img1)
        elif self.current_op == "Sobel Y":
            self.result_np = sobel_y(img1)
        elif self.current_op == "Sobel Combined":
            self.result_np = sobel_combined(img1)
        elif self.current_op == "Prewitt":
            self.result_np = prewitt(img1)
        elif self.current_op == "Canny":
            self.result_np = canny(img1)

        # Tampilkan hasil
        if self.result_np is not None:
            result_pil = Image.fromarray(self.result_np)
            self.show_image(result_pil, self.after_label)




    # ================================================================
    # SAVE RESULT
    # ================================================================
    def save_result(self):
        if self.result_np is None:
            messagebox.showerror("Error", "Tidak ada hasil untuk disimpan.")
            return
        path = filedialog.asksaveasfilename(defaultextension=".png",
                                        filetypes=[("PNG", "*.png"), ("JPEG", "*.jpg;*.jpeg")])
        if not path:
            return
    # result_np disimpan sebagai RGB -> konversi ke BGR untuk cv2.imwrite
        to_save = cv2.cvtColor(self.result_np, cv2.COLOR_RGB2BGR) if self.result_np.ndim==3 else self.result_np
        cv2.imwrite(path, to_save)
        messagebox.showinfo("Saved", "Gambar berhasil disimpan.")



    # ================================================================
    # MENAMPILKAN GAMBAR KE LABEL
    # ================================================================
    def show_image(self, img_pil, widget_label):
        w, h = 300, 250
        img_resized = img_pil.resize((w, h))
        imgtk = ImageTk.PhotoImage(img_resized)
        widget_label.imgtk = imgtk
        widget_label.config(image=imgtk)

