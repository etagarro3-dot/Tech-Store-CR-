"""Contenido ficticio de las maquetas. Los precios ya tienen el formato de la tienda."""

CATEGORIAS = {
    "laptops": {"nombre": "Laptops", "imagen": "categoria_laptops.png"},
    "celulares": {"nombre": "Celulares", "imagen": "categoria_celulares.png"},
    "audio": {"nombre": "Audio", "imagen": "categoria_audio.png"},
    "monitores": {"nombre": "Monitores", "imagen": "categoria_monitores.png"},
    "gaming": {"nombre": "Gaming", "imagen": "categoria_gaming.png"},
    "relojes": {"nombre": "Relojes", "imagen": "categoria_relojes.png"},
    "accesorios": {"nombre": "Accesorios", "imagen": "categoria_accesorios.png"},
}

# Cada lista corresponde a una vista previa. Las imágenes están en assets/images/productos.
PRODUCTOS = {
    "laptops": [
        dict(
            id=1, marca="Apple", nombre="MacBook Air M3 13”", categoria="laptops",
            precio="₡549.900", imagen="macbook_air_m3.png",
            estrellas=5, valoraciones=48, etiqueta="Nuevo",
        ),
        dict(
            id=2, marca="Lenovo", nombre="IdeaPad Slim 3", categoria="laptops",
            precio="₡238.500", imagen="ideapad_slim_3.png",
            estrellas=4, valoraciones=57, etiqueta=None,
        ),
        dict(
            id=3, marca="HP", nombre="Pavilion 15", categoria="laptops",
            precio="₡319.900", imagen="hp_pavilion_15.png",
            estrellas=5, valoraciones=29, etiqueta=None,
        ),
        dict(
            id=4, marca="ASUS", nombre="VivoBook 16", categoria="laptops",
            precio="₡289.900", imagen="vivobook_16.png",
            estrellas=4, valoraciones=41, etiqueta="Oferta",
        ),
        dict(
            id=5, marca="Dell", nombre="Inspiron 14", categoria="laptops",
            precio="₡359.900", imagen="inspiron_14.png",
            estrellas=5, valoraciones=65, etiqueta=None,
        ),
        dict(
            id=6, marca="Acer", nombre="Aspire 5", categoria="laptops",
            precio="₡272.000", imagen="acer_aspire_5.png",
            estrellas=4, valoraciones=21, etiqueta=None,
        ),
        dict(
            id=7, marca="Lenovo", nombre="ThinkPad E14", categoria="laptops",
            precio="₡419.900", imagen="thinkpad_e14.png",
            estrellas=5, valoraciones=82, etiqueta=None,
        ),
        dict(
            id=8, marca="MSI", nombre="Thin 15", categoria="laptops",
            precio="₡474.900", imagen="msi_thin_15.png",
            estrellas=4, valoraciones=26, etiqueta=None,
        ),
        dict(
            id=9, marca="Apple", nombre="MacBook Pro 14", categoria="laptops",
            precio="₡979.900", imagen="macbook_pro_14.png",
            estrellas=5, valoraciones=69, etiqueta=None,
        ),
        dict(
            id=10, marca="ASUS", nombre="Zenbook 14 OLED", categoria="laptops",
            precio="₡519.900", imagen="zenbook_14_oled.png",
            estrellas=5, valoraciones=44, etiqueta="Nuevo",
        ),
        dict(
            id=11, marca="HP", nombre="Victus 16", categoria="laptops",
            precio="₡589.900", imagen="hp_victus_16.png",
            estrellas=4, valoraciones=18, etiqueta=None,
        ),
        dict(
            id=12, marca="Acer", nombre="Nitro V 15", categoria="laptops",
            precio="₡459.900", imagen="acer_nitro_v_15.png",
            estrellas=5, valoraciones=74, etiqueta=None,
        ),
    ],
    "celulares": [
        dict(
            id=13, marca="Samsung", nombre="Galaxy S24 Ultra", categoria="celulares",
            precio="₡629.900", imagen="galaxy_s24_ultra.png",
            estrellas=5, valoraciones=86, etiqueta="Oferta",
        ),
        dict(
            id=14, marca="Apple", nombre="iPhone 15", categoria="celulares",
            precio="₡464.900", imagen="iphone_15.png",
            estrellas=5, valoraciones=112, etiqueta=None,
        ),
        dict(
            id=15, marca="Xiaomi", nombre="Redmi Note 13", categoria="celulares",
            precio="₡114.900", imagen="redmi_note_13.png",
            estrellas=4, valoraciones=53, etiqueta=None,
        ),
        dict(
            id=16, marca="Motorola", nombre="Moto G84", categoria="celulares",
            precio="₡138.900", imagen="moto_g84.png",
            estrellas=4, valoraciones=28, etiqueta=None,
        ),
        dict(
            id=17, marca="Google", nombre="Pixel 8", categoria="celulares",
            precio="₡328.900", imagen="pixel_8.png",
            estrellas=5, valoraciones=48, etiqueta=None,
        ),
        dict(
            id=18, marca="Samsung", nombre="Galaxy A55", categoria="celulares",
            precio="₡219.900", imagen="galaxy_a55.png",
            estrellas=4, valoraciones=97, etiqueta=None,
        ),
        dict(
            id=19, marca="Apple", nombre="iPhone 15 Pro", categoria="celulares",
            precio="₡614.900", imagen="iphone_15_pro.png",
            estrellas=5, valoraciones=63, etiqueta="Nuevo",
        ),
        dict(
            id=20, marca="Honor", nombre="Magic6 Lite", categoria="celulares",
            precio="₡162.900", imagen="magic6_lite.png",
            estrellas=4, valoraciones=46, etiqueta=None,
        ),
        dict(
            id=21, marca="Xiaomi", nombre="POCO X6 Pro", categoria="celulares",
            precio="₡198.900", imagen="poco_x6_pro.png",
            estrellas=5, valoraciones=35, etiqueta="Oferta",
        ),
        dict(
            id=22, marca="Samsung", nombre="Galaxy Z Flip5", categoria="celulares",
            precio="₡448.900", imagen="galaxy_z_flip5.png",
            estrellas=4, valoraciones=29, etiqueta=None,
        ),
        dict(
            id=23, marca="Motorola", nombre="Edge 50 Pro", categoria="celulares",
            precio="₡279.900", imagen="edge_50_pro.png",
            estrellas=5, valoraciones=54, etiqueta=None,
        ),
        dict(
            id=24, marca="OnePlus", nombre="12", categoria="celulares",
            precio="₡389.900", imagen="oneplus_12.png",
            estrellas=5, valoraciones=24, etiqueta=None,
        ),
    ],
    "audio": [
        dict(
            id=25, marca="Sony", nombre="WH-1000XM5", categoria="audio",
            precio="₡189.900", imagen="sony_wh_1000xm5.png",
            estrellas=5, valoraciones=135, etiqueta="Oferta",
        ),
        dict(
            id=26, marca="Apple", nombre="AirPods Pro 2", categoria="audio",
            precio="₡139.900", imagen="airpods_pro_2.png",
            estrellas=5, valoraciones=109, etiqueta=None,
        ),
        dict(
            id=27, marca="JBL", nombre="Flip 6", categoria="audio",
            precio="₡67.900", imagen="jbl_flip_6.png",
            estrellas=5, valoraciones=94, etiqueta=None,
        ),
        dict(
            id=28, marca="Bose", nombre="QuietComfort Ultra", categoria="audio",
            precio="₡228.900", imagen="quietcomfort_ultra.png",
            estrellas=5, valoraciones=74, etiqueta=None,
        ),
        dict(
            id=29, marca="Samsung", nombre="Galaxy Buds2 Pro", categoria="audio",
            precio="₡84.900", imagen="galaxy_buds2_pro.png",
            estrellas=4, valoraciones=49, etiqueta=None,
        ),
        dict(
            id=30, marca="Marshall", nombre="Emberton II", categoria="audio",
            precio="₡94.900", imagen="marshall_emberton_ii.png",
            estrellas=5, valoraciones=37, etiqueta=None,
        ),
        dict(
            id=31, marca="Beats", nombre="Studio Pro", categoria="audio",
            precio="₡159.900", imagen="beats_studio_pro.png",
            estrellas=4, valoraciones=53, etiqueta="Nuevo",
        ),
        dict(
            id=32, marca="Sony", nombre="WF-1000XM5", categoria="audio",
            precio="₡134.900", imagen="sony_wf_1000xm5.png",
            estrellas=5, valoraciones=67, etiqueta=None,
        ),
        dict(
            id=33, marca="JBL", nombre="Go 4", categoria="audio",
            precio="₡26.900", imagen="jbl_go_4.png",
            estrellas=4, valoraciones=81, etiqueta=None,
        ),
        dict(
            id=34, marca="Audio-Technica", nombre="ATH-M50x", categoria="audio",
            precio="₡86.900", imagen="ath_m50x.png",
            estrellas=5, valoraciones=58, etiqueta=None,
        ),
        dict(
            id=35, marca="Logitech", nombre="Z407", categoria="audio",
            precio="₡63.900", imagen="logitech_z407.png",
            estrellas=4, valoraciones=33, etiqueta=None,
        ),
        dict(
            id=36, marca="Anker", nombre="Soundcore Q30", categoria="audio",
            precio="₡44.900", imagen="soundcore_q30.png",
            estrellas=5, valoraciones=74, etiqueta=None,
        ),
    ],
    "monitores": [
        dict(
            id=37, marca="Samsung", nombre="Odyssey G5", categoria="monitores",
            precio="₡159.900", imagen="odyssey_g5.png",
            estrellas=5, valoraciones=51, etiqueta="Nuevo",
        ),
        dict(
            id=38, marca="LG", nombre="UltraGear 24", categoria="monitores",
            precio="₡119.900", imagen="lg_ultragear_24.png",
            estrellas=4, valoraciones=78, etiqueta=None,
        ),
        dict(
            id=39, marca="Dell", nombre="S2721QS", categoria="monitores",
            precio="₡179.900", imagen="dell_s2721qs.png",
            estrellas=5, valoraciones=38, etiqueta=None,
        ),
        dict(
            id=40, marca="ASUS", nombre="ProArt PA278QV", categoria="monitores",
            precio="₡209.900", imagen="asus_proart_pa278qv.png",
            estrellas=5, valoraciones=42, etiqueta=None,
        ),
        dict(
            id=41, marca="AOC", nombre="24G2", categoria="monitores",
            precio="₡99.900", imagen="aoc_24g2.png",
            estrellas=4, valoraciones=53, etiqueta=None,
        ),
        dict(
            id=42, marca="BenQ", nombre="GW2480", categoria="monitores",
            precio="₡82.900", imagen="benq_gw2480.png",
            estrellas=4, valoraciones=65, etiqueta=None,
        ),
        dict(
            id=43, marca="MSI", nombre="G274F", categoria="monitores",
            precio="₡129.900", imagen="msi_g274f.png",
            estrellas=5, valoraciones=24, etiqueta="Oferta",
        ),
        dict(
            id=44, marca="Xiaomi", nombre="A22i", categoria="monitores",
            precio="₡58.900", imagen="xiaomi_a22i.png",
            estrellas=4, valoraciones=13, etiqueta=None,
        ),
        dict(
            id=45, marca="Apple", nombre="Studio Display", categoria="monitores",
            precio="₡969.900", imagen="apple_studio_display.png",
            estrellas=5, valoraciones=39, etiqueta=None,
        ),
        dict(
            id=46, marca="LG", nombre="UltraWide 34", categoria="monitores",
            precio="₡229.900", imagen="lg_ultrawide_34.png",
            estrellas=5, valoraciones=28, etiqueta=None,
        ),
        dict(
            id=47, marca="Samsung", nombre="Smart Monitor M8", categoria="monitores",
            precio="₡299.900", imagen="smart_monitor_m8.png",
            estrellas=4, valoraciones=48, etiqueta=None,
        ),
        dict(
            id=48, marca="Gigabyte", nombre="M28U", categoria="monitores",
            precio="₡315.900", imagen="gigabyte_m28u.png",
            estrellas=5, valoraciones=31, etiqueta=None,
        ),
    ],
    "gaming": [
        dict(
            id=49, marca="Sony", nombre="Control DualSense", categoria="gaming",
            precio="₡39.900", imagen="control_dualsense.png",
            estrellas=5, valoraciones=124, etiqueta=None,
        ),
        dict(
            id=50, marca="Microsoft", nombre="Xbox Series S", categoria="gaming",
            precio="₡184.900", imagen="xbox_series_s.png",
            estrellas=5, valoraciones=85, etiqueta=None,
        ),
        dict(
            id=51, marca="Nintendo", nombre="Switch OLED", categoria="gaming",
            precio="₡197.900", imagen="switch_oled.png",
            estrellas=5, valoraciones=112, etiqueta="Oferta",
        ),
        dict(
            id=52, marca="Logitech", nombre="G502 Hero", categoria="gaming",
            precio="₡32.900", imagen="g502_hero.png",
            estrellas=5, valoraciones=158, etiqueta=None,
        ),
        dict(
            id=53, marca="Sony", nombre="PS5 Slim", categoria="gaming",
            precio="₡324.900", imagen="ps5_slim.png",
            estrellas=5, valoraciones=97, etiqueta="Nuevo",
        ),
        dict(
            id=54, marca="HyperX", nombre="Cloud III", categoria="gaming",
            precio="₡54.900", imagen="hyperx_cloud_iii.png",
            estrellas=4, valoraciones=42, etiqueta=None,
        ),
        dict(
            id=55, marca="Razer", nombre="BlackWidow V3", categoria="gaming",
            precio="₡69.900", imagen="blackwidow_v3.png",
            estrellas=4, valoraciones=34, etiqueta=None,
        ),
        dict(
            id=56, marca="Microsoft", nombre="Control Xbox", categoria="gaming",
            precio="₡37.900", imagen="control_xbox.png",
            estrellas=5, valoraciones=68, etiqueta=None,
        ),
        dict(
            id=57, marca="Logitech", nombre="Volante G29", categoria="gaming",
            precio="₡159.900", imagen="volante_g29.png",
            estrellas=5, valoraciones=54, etiqueta=None,
        ),
        dict(
            id=58, marca="Valve", nombre="Steam Deck OLED", categoria="gaming",
            precio="₡359.900", imagen="steam_deck_oled.png",
            estrellas=5, valoraciones=73, etiqueta=None,
        ),
        dict(
            id=59, marca="Nintendo", nombre="Switch Lite", categoria="gaming",
            precio="₡129.900", imagen="switch_lite.png",
            estrellas=4, valoraciones=39, etiqueta=None,
        ),
        dict(
            id=60, marca="Elgato", nombre="Stream Deck MK.2", categoria="gaming",
            precio="₡87.900", imagen="stream_deck_mk2.png",
            estrellas=5, valoraciones=45, etiqueta=None,
        ),
    ],
    "relojes": [
        dict(
            id=61, marca="Apple", nombre="Watch Ultra 2", categoria="relojes",
            precio="₡449.900", imagen="apple_watch_ultra_2.png",
            estrellas=5, valoraciones=32, etiqueta=None,
        ),
        dict(
            id=62, marca="Samsung", nombre="Galaxy Watch6", categoria="relojes",
            precio="₡139.900", imagen="galaxy_watch6.png",
            estrellas=5, valoraciones=73, etiqueta="Nuevo",
        ),
        dict(
            id=63, marca="Xiaomi", nombre="Smart Band 8", categoria="relojes",
            precio="₡23.900", imagen="smart_band_8.png",
            estrellas=4, valoraciones=137, etiqueta=None,
        ),
        dict(
            id=64, marca="Garmin", nombre="Forerunner 265", categoria="relojes",
            precio="₡244.900", imagen="garmin_forerunner_265.png",
            estrellas=5, valoraciones=62, etiqueta=None,
        ),
        dict(
            id=65, marca="Huawei", nombre="Watch GT 4", categoria="relojes",
            precio="₡134.900", imagen="huawei_watch_gt_4.png",
            estrellas=4, valoraciones=38, etiqueta=None,
        ),
        dict(
            id=66, marca="Apple", nombre="Watch SE 2", categoria="relojes",
            precio="₡149.900", imagen="apple_watch_se_2.png",
            estrellas=5, valoraciones=96, etiqueta=None,
        ),
        dict(
            id=67, marca="Amazfit", nombre="GTS 4 Mini", categoria="relojes",
            precio="₡49.900", imagen="amazfit_gts_4_mini.png",
            estrellas=4, valoraciones=41, etiqueta=None,
        ),
        dict(
            id=68, marca="Fitbit", nombre="Versa 4", categoria="relojes",
            precio="₡109.900", imagen="fitbit_versa_4.png",
            estrellas=4, valoraciones=58, etiqueta=None,
        ),
        dict(
            id=69, marca="Garmin", nombre="Venu 3", categoria="relojes",
            precio="₡259.900", imagen="garmin_venu_3.png",
            estrellas=5, valoraciones=36, etiqueta="Oferta",
        ),
        dict(
            id=70, marca="Samsung", nombre="Galaxy Fit3", categoria="relojes",
            precio="₡28.900", imagen="galaxy_fit3.png",
            estrellas=4, valoraciones=47, etiqueta=None,
        ),
        dict(
            id=71, marca="Huawei", nombre="Band 9", categoria="relojes",
            precio="₡26.900", imagen="huawei_band_9.png",
            estrellas=4, valoraciones=84, etiqueta=None,
        ),
        dict(
            id=72, marca="Amazfit", nombre="T-Rex 2", categoria="relojes",
            precio="₡124.900", imagen="amazfit_t_rex_2.png",
            estrellas=5, valoraciones=52, etiqueta=None,
        ),
    ],
    "accesorios": [
        dict(
            id=73, marca="Logitech", nombre="MX Master 3S", categoria="accesorios",
            precio="₡59.900", imagen="mx_master_3s.png",
            estrellas=5, valoraciones=86, etiqueta="Nuevo",
        ),
        dict(
            id=74, marca="Apple", nombre="Magic Keyboard", categoria="accesorios",
            precio="₡68.900", imagen="magic_keyboard.png",
            estrellas=5, valoraciones=68, etiqueta=None,
        ),
        dict(
            id=75, marca="Anker", nombre="Nano 30 W", categoria="accesorios",
            precio="₡16.900", imagen="anker_nano_30w.png",
            estrellas=5, valoraciones=104, etiqueta=None,
        ),
        dict(
            id=76, marca="SanDisk", nombre="Extreme SSD 1 TB", categoria="accesorios",
            precio="₡83.900", imagen="sandisk_extreme_ssd_1tb.png",
            estrellas=5, valoraciones=89, etiqueta=None,
        ),
        dict(
            id=77, marca="Belkin", nombre="Cable USB-C", categoria="accesorios",
            precio="₡9.900", imagen="belkin_cable_usb_c.png",
            estrellas=4, valoraciones=34, etiqueta=None,
        ),
        dict(
            id=78, marca="Logitech", nombre="Webcam C920", categoria="accesorios",
            precio="₡42.900", imagen="logitech_webcam_c920.png",
            estrellas=5, valoraciones=57, etiqueta=None,
        ),
        dict(
            id=79, marca="Ugreen", nombre="Hub USB-C", categoria="accesorios",
            precio="₡23.900", imagen="ugreen_hub_usb_c.png",
            estrellas=4, valoraciones=48, etiqueta=None,
        ),
        dict(
            id=80, marca="Kingston", nombre="DataTraveler 128 GB", categoria="accesorios",
            precio="₡8.900", imagen="datatraveler_128gb.png",
            estrellas=5, valoraciones=132, etiqueta="Oferta",
        ),
        dict(
            id=81, marca="Samsung", nombre="Batería 10.000 mAh", categoria="accesorios",
            precio="₡27.900", imagen="bateria_samsung_10000.png",
            estrellas=4, valoraciones=61, etiqueta=None,
        ),
        dict(
            id=82, marca="Apple", nombre="Cargador MagSafe", categoria="accesorios",
            precio="₡29.900", imagen="apple_cargador_magsafe.png",
            estrellas=5, valoraciones=91, etiqueta=None,
        ),
        dict(
            id=83, marca="Targus", nombre="Mochila CityLite", categoria="accesorios",
            precio="₡38.900", imagen="mochila_citylite.png",
            estrellas=4, valoraciones=22, etiqueta=None,
        ),
        dict(
            id=84, marca="Kensington", nombre="Soporte para laptop", categoria="accesorios",
            precio="₡21.900", imagen="soporte_para_laptop.png",
            estrellas=5, valoraciones=46, etiqueta=None,
        ),
    ],
}

# La portada comparte los mismos cuatro registros con sus respectivas categorías.
DESTACADOS = [
    PRODUCTOS["laptops"][0],
    PRODUCTOS["celulares"][0],
    PRODUCTOS["gaming"][0],
    PRODUCTOS["relojes"][0],
]
