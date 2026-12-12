#!/usr/bin/env python3
"""Before Your Surgery page (English + Spanish): /patient-resources/before-surgery/ (+ index-es.html).

Sources (Northwell / Lenox Hill handouts Dr. Kim supplied, 2026-12-10):
  forms/pdf/preop-history-physical.pdf   Lenox Hill Pre-Operative History and Physical (LHNSG112)
  forms/pdf/preop-testing-orders.pdf     Lenox Hill Pre-Operative Testing Orders (LHPHY804), tests left unchecked
  forms/pdf/anesthesia-day-of-procedure.pdf   Northwell Health Anesthesia "Day of Your Procedure"
  forms/pdf/preop-glp1-medications.pdf, preop-sglt2-medications.pdf   Northwell Anesthesia, last updated 11/12/2024
  MEETH Ambulatory Surgery "Escort Information" flyer (photo)
  MEETH "Frequently Asked Questions" PDF (meeth.northwell.edu/sites/northwell.edu/files/2023-03/frequently-asked-questions-MEETH.pdf)
  MEETH "Preparing for Surgery" booklet (PDF Dr. Kim supplied 2026-12-11): day-before call, 6 PM rule, phone numbers, help at home
  meeth.northwell.edu/ambulatory-surgery (read 2026-12-11): arrival, pre-op, OR, recovery, after discharge
  NHPP Preoperative Medicine flyer (photo)
  Subway: MTA Subway Stations, data.ny.gov 39hk-dx4f, nearest to NYC GeoSearch point for 261 E 78th St (2026-12-10)
Called from build_guides.build(), which passes the shared header/footer and adds the URLs to the sitemap.
"""
import html, json, os

PDF = "/forms/pdf/"

GLP1 = [  # generic, brand, (en, es)
    ("Dulaglutide", "Trulicity", "1 week", "1 semana"),
    ("Exenatide (extended release)", "Bydureon BCise", "1 week", "1 semana"),
    ("Exenatide (immediate release)", "Byetta", "1 day", "1 día"),
    ("Liraglutide; liraglutide/insulin degludec", "Saxenda, Victoza; Xultophy", "1 day", "1 día"),
    ("Semaglutide (injection)", "Ozempic, Wegovy", "1 week", "1 semana"),
    ("Semaglutide (pill)", "Rybelsus", "1 day", "1 día"),
    ("Tirzepatide", "Mounjaro, Zepbound", "1 week", "1 semana"),
    ("Insulin glargine/lixisenatide", "Soliqua", "1 day", "1 día"),
]
SGLT2 = [
    ("Canagliflozin (and with metformin)", "Invokana, Invokamet", "3 days", "3 días"),
    ("Dapagliflozin (and combinations)", "Farxiga, Xigduo, Qtern, Qternmet XR", "3 days", "3 días"),
    ("Empagliflozin (and combinations)", "Jardiance, Synjardy, Glyxambi", "3 days", "3 días"),
    ("Sotagliflozin", "Inpefa", "3 days", "3 días"),
    ("Bexagliflozin", "Brenzavvy", "3 days", "3 días"),
    ("Ertugliflozin (and combinations)", "Steglatro, Segluromet, Steglujan", "4 days", "4 días"),
]
ESCORTS = [  # name, phone, (en note, es note), url
    ("Medical Chaperone", "(212) 472-1954",
     ("Can often arrange a same-day escort if staffed. Manhattan weekdays (14th to 100th Street): $46 per hour, 2-hour minimum. Evenings after 8 PM, weekends, and holidays: $56 per hour, 2-hour minimum. You pay the taxi or car fare.",
      "A menudo puede conseguir un acompañante el mismo día si tiene personal. Manhattan, días de semana (de la calle 14 a la 100): $46 por hora, mínimo 2 horas. Después de las 8 p. m., fines de semana y feriados: $56 por hora, mínimo 2 horas. Usted paga el taxi o el auto."),
     "https://discreetchaperone.com/"),
    ("Partners in Care (VNS Health)", "(888) 735-8913",
     ("Call at least 24 hours ahead; same-day may be possible with 2 to 3 hours' notice before discharge. About $114 for 4 hours, out of pocket.",
      "Llame al menos 24 horas antes; puede ser posible el mismo día con 2 a 3 horas de aviso antes del alta. Alrededor de $114 por 4 horas, pagado por usted."),
     "https://www.vnshealth.org/home-care/"),
    ("Allure Home Care", "(646) 994-0191",
     ("Please give 24 hours' notice; same-day service is hard to arrange. $160 for up to 4 hours. You pay your own transportation.",
      "Avise con 24 horas de anticipación; es difícil conseguir servicio el mismo día. $160 por hasta 4 horas. Usted paga su transporte."),
     "https://allurehomecare.com"),
]

C = {
    "en": {
        "path": "/patient-resources/before-surgery/",
        "title": "Before Your Surgery: Pre-Op Instructions and Forms",
        "desc": "How to get ready for hand surgery with Dr. Raymond Y. Kim at Lenox Hill Hospital and Northwell: medical clearance forms, medications to stop (GLP-1, SGLT-2), arranging a ride home, and what to expect on the day.",
        "eyebrow": "Patient Resources",
        "h1": "Before Your Surgery",
        "lede": "Everything you need to get ready, with a simple checklist at the end. Questions? Call Dr. Kim's office at (718) 208-1440.",
        "dl_btn": "Download the forms", "pom_btn": "Book your pre-operative optimization visit: (844) 633-7736",
        "k1": "Checklist", "h1s": "Your checklist", "check_intro": "Before surgery, go through these five steps and tap each box when it is done.",
        "steps": [  # (title, when, text, anchor, link label)
            ("Book your pre-operative optimization visit", "As soon as your surgery date is set", "This visit makes sure it is safe for you to have surgery and anesthesia. If the office tells you that you need one, call Northwell Preoperative Medicine at <strong>(844) 633-7736</strong>. It is one visit, and you do not need to bring any forms.", "#clearance", "Optimization visit details"),
            ("Check your medicines", "At least 1 week before surgery", "Some diabetes and weight-loss medicines, such as Ozempic, Wegovy, Mounjaro, Zepbound, Jardiance, or Farxiga, must be stopped before surgery. Do not stop a blood thinner unless you are told to.", "#medications", "Which medicines to stop"),
            ("Plan your ride home", "Before surgery day", "An adult must take you home after anesthesia. You cannot go home alone, by taxi, or by rideshare.", "#ride", "Escort services if you need one"),
            ("Get your arrival time", "Before surgery", "You will be told when to arrive and when to stop eating and drinking. Follow these exactly, or your surgery may need to be moved. If no one has called you by the night before, do not eat anything after midnight.", "#no-call", "No call the night before?"),
            ("On surgery day", "Day of surgery", "Wear a loose shirt. Take off rings on the hand having surgery. Bring your ID, insurance card, and a list of your medicines.", "#day", "What to expect"),
        ],
        "timing_h": "Timing for your optimization visit",
        "timing": [
            "The history and physical must be done <strong>within 30 days</strong> of surgery.",
            "Blood tests are good for <strong>60 days</strong>, from a certified (CLIA) laboratory.",
            "An EKG is good for <strong>6 months</strong> (3 months if you have diabetes); a chest X-ray for 1 year.",
            "If you have a pacemaker or defibrillator, a device check within 3 months is needed.",
        ],
        "k2": "Pre-operative optimization", "h2": "Your pre-operative optimization visit", "rec": "Recommended", "h2_intro": "Before surgery, a doctor reviews your health, medicines, and any tests you need to make sure it is safe for you to have surgery and anesthesia. Dr. Kim recommends doing this visit at Northwell Preoperative Medicine. Use the forms only if you go to your own doctor instead.",
        "pcp_h": "Your own primary care doctor or specialist",
        "pcp": "Only if you are not going to Northwell Preoperative Medicine. Bring the History and Physical and Testing Orders forms below to each doctor who is clearing you, and ask them to fax the completed forms and test results to Dr. Kim's office at (646) 362-3000.",
        "pom_h": "Northwell Preoperative Medicine",
        "pom": "A one-stop pre-surgery visit with primary care physicians, five days a week, and direct booking. You do not need to bring any forms; they handle your exam, tests, and paperwork with Dr. Kim's office.",
        "pom_addr": "261 East 78th Street, 1st Floor, New York, NY 10075",
        "pom_phone": "(844) 633-7736", "pom_vanity": "(844) MED-PREO", "pom_map": "Map of Northwell Preoperative Medicine, 261 East 78th Street", "sub_h": "Subway", "sub": "77 St (6) at Lexington Avenue, closest<br>72 St (Q) and 86 St (Q) on Second Avenue, both step-free accessible",
        "k3": "Medications", "h3": "Medicines to stop before surgery",
        "med_intro": "Northwell Health Anesthesia asks patients to stop these medicines before surgery. They can slow digestion or affect blood sugar and increase the risk of anesthesia. Check with the doctor who prescribes them about your blood sugar plan while you are off them.",
        "glp1_h": "GLP-1 medicines", "sglt2_h": "SGLT-2 inhibitors",
        "th": ("Medicine", "Brand names", "Stop this long before surgery"),
        "med_note": "From Northwell Health Anesthesia, last updated November 12, 2024.",
        "bt_h": "Blood thinners and supplements",
        "bt": "Tell Dr. Kim and the anesthesia team about every medicine you take, including aspirin, blood thinners (such as warfarin, Eliquis, Xarelto, or Plavix), vitamins, and herbal supplements. Do not stop a blood thinner unless you are told to.",
        "k4": "Getting home", "h4": "Arrange a ride home",
        "ride": "Plan for a family member or friend to pick you up, and if possible to stay with you for the first 24 hours. If no one is available, these services provide a trained escort to take you home. Call ahead; prices are from the hospital's flyer and may change.",
        "esc_note": "Listed for convenience. Northwell Health does not endorse these companies.",
        "call": "Call", "site": "Website",
        "k5": "Day of surgery", "h5": "What to expect on the day",
        "day": [
            ("Wear and bring", "Wear a loose shirt with wide sleeves or a button-down. Take off rings and jewelry on the hand having surgery. Remove nail polish and acrylic or gel nails before you come, because they make it harder to monitor you. Bring your ID, insurance card, and a list of your medicines. Leave valuables at home."),
            ("Meeting your anesthesia team", "An anesthesiologist will meet you, ask about your health, medicines, allergies, and any past problems with anesthesia, and answer your questions."),
            ("Anesthesia for hand surgery", "Most hand surgery is done with a nerve block that numbs the arm, often with medicine through an IV to help you relax. Some procedures use only local numbing medicine, and some use general anesthesia. Your team will plan this with you."),
            ("After you wake up", "Nausea, a sore throat, a dry mouth, or itching can happen and usually pass quickly. A nerve block can keep your arm numb for many hours, so protect it and start your pain medicine as directed before it wears off."),
        ],
        "nc_h": "No call from the hospital the night before?",
        "nc": "The hospital or surgery center should call you before surgery with your arrival time and eating and drinking instructions. If for some reason no one has called you by the night before, the safe thing to do is <strong>not eat anything after midnight</strong> the night before your surgery.",
        "meeth_tag": "Surgery at MEETH", "step": "Step",
        "meeth_h": "If your surgery is at Manhattan Eye, Ear &amp; Throat Hospital",
        "meeth_p": "Yes, the name says eye, ear, and throat, but no one will be checking your ears. MEETH does a lot of orthopedic surgery and is very well equipped for it. Here is how the day goes at its outpatient surgery center, step by step.",
        "meeth_addr": "210 East 64th Street, New York, NY 10065",
        "meeth": [
            ("The business day before", "A nurse calls you to go over your health and tell you what time to arrive, where to go, and when to stop eating and drinking. For a Monday surgery, the call comes the Friday before. No call by 6 PM? Call Ambulatory Surgery at (212) 605-3759. If you still have not heard by the night before, do not eat anything after midnight. Fill any prescriptions Dr. Kim gave you before surgery, so you do not need to stop at a pharmacy on the way home."),
            ("Arrival and check-in", "Enter through the main entrance at 210 East 64th Street. A registrar checks your ID, insurance, and payment. Your support person gets text updates when you go into the operating room, reach recovery, and are ready for visitors."),
            ("Getting ready", "You change into a gown. A nurse checks your vital signs and reviews your medicines, so bring your medicine list. You meet your anesthesiologist, Dr. Kim marks the surgery site, and you sign the consent form."),
            ("Surgery", "The operating room is kept cool, and warm blankets are provided. Your team watches you the whole time."),
            ("Recovery", "Nurses monitor you and offer light snacks and drinks. Your support person can join you once you are settled. You go home when you are alert, eating and drinking, and your pain and nausea are under control, with written instructions."),
            ("At home", "An automated call checks on you about 24 hours later. Make sure your follow-up visit with Dr. Kim is scheduled."),
        ],
        "meeth_faq": "MEETH frequently asked questions (PDF)",
        "ph_h": "MEETH phone numbers",
        "ph": [("To cancel or reschedule surgery: Dr. Kim's office", "(718) 208-1440"), ("Ambulatory Surgery (arrival time)", "(212) 605-3759"),
               ("Pre-Admission Services", "(212) 605-3776"), ("Admitting", "(212) 605-3730"), ("Recovery Room", "(212) 702-7532"),
               ("Anesthesia", "(212) 434-2878"), ("Anesthesia billing", "(914) 666-8866"), ("Medical records", "(212) 605-3712"),
               ("Patient Experience", "(212) 702-7490")],
        "bill_h": "Your bills after surgery",
        "bill_p": "You or your insurance will usually get three separate bills: one for the hospital, one for your surgeon's services, and one for anesthesia. For questions about a bill, call the number printed on that bill.",
        "bill_cs": "Northwell billing customer service: <a href=\"tel:+18882144065\">(888) 214-4065</a>, Monday to Thursday 9 AM to 8 PM, Friday 9 AM to 5 PM. Ask about payment plans or financial assistance if you cannot pay in full.",
        "loc_h": "Where will my surgery be?",
        "loc_p": "Most of Dr. Kim's elective (scheduled) surgeries are at <strong>Manhattan Eye, Ear &amp; Throat Hospital (MEETH)</strong>, 210 East 64th Street. Unless you are told otherwise, plan on MEETH. Dr. Kim's office will specifically tell you if your surgery will be at Lenox Hill Hospital or Northwell Greenwich Village Hospital.",
        "loc_a": "What to expect at MEETH", "loc_map": "Map of Manhattan Eye, Ear & Throat Hospital, 210 East 64th Street",
        "where_h": "Where Dr. Kim operates", "where_p": "Dr. Kim operates at three Northwell hospitals in Manhattan: Lenox Hill Hospital, Manhattan Eye, Ear &amp; Throat Hospital (MEETH), and Northwell Greenwich Village Hospital. Most elective surgeries are at MEETH, and the office will tell you if yours will be somewhere else.", "where_a": "Hospital addresses, maps, and subway",
        "dir": "Directions",
        "k6": "Forms", "h6": "Download the forms",
        "forms_intro": "If you are going to Northwell Preoperative Medicine, you do not need the first two forms. If you are seeing your own primary care doctor or a specialist for clearance, print them and bring them to that visit. They are filled in with Dr. Kim's name and fax number, and you can type into them on a computer.",
        "forms": [
            ("preop-history-physical.pdf", "Pre-operative History and Physical", "Only if not using Northwell Preoperative Medicine. For your own doctor to complete (2 pages)."),
            ("preop-testing-orders.pdf", "Pre-operative Testing Orders", "Only if not using Northwell Preoperative Medicine. Lists which tests you may need."),
            ("preop-glp1-medications.pdf", "GLP-1 medicines: when to stop", "Northwell Health Anesthesia chart."),
            ("preop-sglt2-medications.pdf", "SGLT-2 inhibitors: when to stop", "Northwell Health Anesthesia chart."),
            ("anesthesia-day-of-procedure.pdf", "Day of Your Procedure: anesthesia", "Northwell Health Anesthesia handout."),
        ],
        "pdf": "PDF",
        "after_h": "After surgery",
        "after": "See the recovery guides for your procedure and how to care for your dressing, splint, or cast.",
        "after_link": "Recovery guides",
        "note": "This page is general information. Follow the specific instructions you receive from Dr. Kim's office, the hospital, and your anesthesia team.",
    },
    "es": {
        "path": "/patient-resources/before-surgery/index-es.html",
        "title": "Antes de su cirugía: instrucciones y formularios",
        "desc": "Cómo prepararse para una cirugía de mano con el Dr. Raymond Y. Kim en Lenox Hill Hospital y Northwell: formularios de evaluación médica, medicamentos que debe suspender (GLP-1, SGLT-2), cómo regresar a casa y qué esperar el día de la cirugía.",
        "eyebrow": "Recursos para pacientes",
        "h1": "Antes de su cirugía",
        "lede": "Todo lo que necesita para prepararse, con una lista sencilla al final. ¿Preguntas? Llame a la oficina del Dr. Kim al (718) 208-1440.",
        "dl_btn": "Descargar los formularios", "pom_btn": "Pida su visita de optimización preoperatoria: (844) 633-7736",
        "k1": "Lista", "h1s": "Su lista", "check_intro": "Antes de la cirugía, revise estos cinco pasos y marque cada casilla cuando lo haya hecho.",
        "steps": [
            ("Pida su visita de optimización preoperatoria", "En cuanto tenga la fecha de la cirugía", "Esta visita asegura que sea seguro para usted tener la cirugía y la anestesia. Si la oficina le dice que la necesita, llame a Northwell Preoperative Medicine al <strong>(844) 633-7736</strong>. Es una sola visita y no necesita traer formularios.", "#clearance", "Detalles de la visita de optimización"),
            ("Revise sus medicamentos", "Al menos 1 semana antes de la cirugía", "Algunos medicamentos para la diabetes y para bajar de peso, como Ozempic, Wegovy, Mounjaro, Zepbound, Jardiance o Farxiga, deben suspenderse antes de la cirugía. No deje un anticoagulante a menos que se lo indiquen.", "#medications", "Qué medicamentos suspender"),
            ("Organice cómo regresar a casa", "Antes del día de la cirugía", "Un adulto debe llevarlo a casa después de la anestesia. No puede irse solo, en taxi ni en un auto de aplicación.", "#ride", "Servicios de acompañante si lo necesita"),
            ("Pregunte su hora de llegada", "Antes de la cirugía", "Le dirán a qué hora llegar y cuándo dejar de comer y beber. Siga estas instrucciones exactamente; de lo contrario, puede que haya que cambiar la fecha de la cirugía. Si nadie lo ha llamado antes de la noche anterior, no coma nada después de la medianoche.", "#no-call", "¿No lo llamaron la noche anterior?"),
            ("El día de la cirugía", "Día de la cirugía", "Use una camisa holgada. Quítese los anillos de la mano que van a operar. Traiga su identificación, su tarjeta del seguro y una lista de sus medicamentos.", "#day", "Qué esperar"),
        ],
        "timing_h": "Plazos de su visita de optimización",
        "timing": [
            "La historia clínica y el examen físico deben hacerse <strong>dentro de los 30 días</strong> antes de la cirugía.",
            "Los análisis de sangre valen por <strong>60 días</strong> y deben hacerse en un laboratorio certificado (CLIA).",
            "El electrocardiograma vale por <strong>6 meses</strong> (3 meses si tiene diabetes); la radiografía de tórax, por 1 año.",
            "Si tiene marcapasos o desfibrilador, se necesita una revisión del aparato dentro de los 3 meses.",
        ],
        "k2": "Optimización preoperatoria", "h2": "Su visita de optimización preoperatoria", "rec": "Recomendado", "h2_intro": "Antes de la cirugía, un médico revisa su salud, sus medicamentos y las pruebas que necesite para asegurar que sea seguro para usted tener la cirugía y la anestesia. El Dr. Kim recomienda hacer esta visita en Northwell Preoperative Medicine. Use los formularios solo si va a su propio médico.",
        "pcp_h": "Su propio médico de cabecera o especialista",
        "pcp": "Solo si no va a Northwell Preoperative Medicine. Lleve los formularios de Historia clínica y examen físico y de Órdenes de pruebas a cada médico que lo evalúe, y pídales que envíen por fax los formularios completos y los resultados a la oficina del Dr. Kim al (646) 362-3000.",
        "pom_h": "Northwell Preoperative Medicine",
        "pom": "Una sola visita antes de la cirugía con médicos de atención primaria, cinco días a la semana, con citas directas. No necesita traer formularios; ellos se encargan del examen, las pruebas y los papeles con la oficina del Dr. Kim.",
        "pom_addr": "261 East 78th Street, 1.er piso, New York, NY 10075",
        "pom_phone": "(844) 633-7736", "pom_vanity": "(844) MED-PREO", "pom_map": "Mapa de Northwell Preoperative Medicine, 261 East 78th Street", "sub_h": "Metro", "sub": "77 St (6) en Lexington Avenue, la más cercana<br>72 St (Q) y 86 St (Q) en Second Avenue, ambas accesibles sin escaleras",
        "k3": "Medicamentos", "h3": "Medicamentos que debe suspender antes de la cirugía",
        "med_intro": "Northwell Health Anesthesia pide a los pacientes que suspendan estos medicamentos antes de la cirugía. Pueden hacer más lenta la digestión o afectar el azúcar en la sangre y aumentar el riesgo de la anestesia. Consulte con el médico que se los receta sobre cómo controlar su azúcar mientras no los toma.",
        "glp1_h": "Medicamentos GLP-1", "sglt2_h": "Inhibidores de SGLT-2",
        "th": ("Medicamento", "Nombres de marca", "Suspéndalo este tiempo antes"),
        "med_note": "De Northwell Health Anesthesia, actualizado el 12 de noviembre de 2024.",
        "bt_h": "Anticoagulantes y suplementos",
        "bt": "Informe al Dr. Kim y al equipo de anestesia sobre todos los medicamentos que toma, incluidos la aspirina, los anticoagulantes (como warfarina, Eliquis, Xarelto o Plavix), las vitaminas y los suplementos de hierbas. No deje un anticoagulante a menos que se lo indiquen.",
        "k4": "Regreso a casa", "h4": "Organice cómo regresar a casa",
        "ride": "Planee que un familiar o un amigo lo recoja y, si es posible, que se quede con usted las primeras 24 horas. Si nadie puede, estos servicios ofrecen un acompañante capacitado para llevarlo a casa. Llame con anticipación; los precios son del folleto del hospital y pueden cambiar.",
        "esc_note": "Se incluyen para su conveniencia. Northwell Health no respalda a estas compañías.",
        "call": "Llamar", "site": "Sitio web",
        "k5": "Día de la cirugía", "h5": "Qué esperar ese día",
        "day": [
            ("Qué ponerse y qué traer", "Use una camisa holgada con mangas anchas o con botones. Quítese los anillos y las joyas de la mano que van a operar. Quítese el esmalte y las uñas acrílicas o de gel antes de venir, porque dificultan el monitoreo. Traiga su identificación, su tarjeta del seguro y una lista de sus medicamentos. Deje los objetos de valor en casa."),
            ("Su equipo de anestesia", "Un anestesiólogo lo verá, le preguntará sobre su salud, sus medicamentos, sus alergias y cualquier problema anterior con la anestesia, y responderá sus preguntas."),
            ("Anestesia para la cirugía de mano", "La mayoría de las cirugías de mano se hacen con un bloqueo nervioso que adormece el brazo, a menudo con medicamento por vía intravenosa para ayudarlo a relajarse. Algunos procedimientos usan solo anestesia local y otros usan anestesia general. Su equipo lo planeará con usted."),
            ("Al despertar", "Pueden presentarse náuseas, dolor de garganta, boca seca o picazón, que por lo general pasan rápido. Un bloqueo nervioso puede mantener el brazo adormecido por muchas horas, así que protéjalo y empiece su medicamento para el dolor como se le indique antes de que se pase el efecto."),
        ],
        "nc_h": "¿No lo llamó el hospital la noche anterior?",
        "nc": "El hospital o el centro de cirugía debe llamarlo antes de la cirugía con su hora de llegada y las instrucciones sobre comer y beber. Si por alguna razón nadie lo ha llamado antes de la noche anterior, lo más seguro es <strong>no comer nada después de la medianoche</strong> la noche antes de su cirugía.",
        "meeth_tag": "Cirugía en MEETH", "step": "Paso",
        "meeth_h": "Si su cirugía es en Manhattan Eye, Ear &amp; Throat Hospital",
        "meeth_p": "Sí, el nombre dice ojos, oídos y garganta, pero nadie le va a revisar los oídos. En MEETH se hacen muchas cirugías ortopédicas y está muy bien equipado para ellas. Así es el día en su centro de cirugía ambulatoria, paso a paso.",
        "meeth_addr": "210 East 64th Street, New York, NY 10065",
        "meeth": [
            ("El día hábil anterior", "Una enfermera lo llama para repasar su salud y decirle a qué hora llegar, adónde ir y cuándo dejar de comer y beber. Si su cirugía es un lunes, la llamada será el viernes anterior. ¿No lo han llamado a las 6 p. m.? Llame a Cirugía Ambulatoria al (212) 605-3759. Si todavía no sabe nada la noche anterior, no coma nada después de la medianoche. Surta antes de la cirugía las recetas que le dio el Dr. Kim, para no tener que pasar por la farmacia al volver a casa."),
            ("Llegada y registro", "Entre por la entrada principal en 210 East 64th Street. Un registrador revisa su identificación, su seguro y el pago. Su acompañante recibe mensajes de texto cuando usted entra al quirófano, llega a recuperación y puede recibir visitas."),
            ("Preparación", "Se cambia a una bata. Una enfermera toma sus signos vitales y revisa sus medicamentos, así que traiga su lista de medicamentos. Conoce a su anestesiólogo, el Dr. Kim marca el sitio de la cirugía y usted firma el consentimiento."),
            ("Cirugía", "El quirófano se mantiene fresco y le dan mantas calientes. Su equipo lo vigila todo el tiempo."),
            ("Recuperación", "Las enfermeras lo vigilan y le ofrecen bocadillos y bebidas ligeras. Su acompañante puede estar con usted cuando esté instalado. Se va a casa cuando está alerta, come y bebe, y el dolor y las náuseas están controlados, con instrucciones por escrito."),
            ("En casa", "Una llamada automática le pregunta cómo está unas 24 horas después. Asegúrese de tener programada su cita de seguimiento con el Dr. Kim."),
        ],
        "meeth_faq": "Preguntas frecuentes de MEETH (PDF, en inglés)",
        "ph_h": "Teléfonos de MEETH",
        "ph": [("Para cancelar o cambiar la cirugía: oficina del Dr. Kim", "(718) 208-1440"), ("Cirugía Ambulatoria (hora de llegada)", "(212) 605-3759"),
               ("Servicios de Preadmisión", "(212) 605-3776"), ("Admisiones", "(212) 605-3730"), ("Sala de recuperación", "(212) 702-7532"),
               ("Anestesia", "(212) 434-2878"), ("Facturación de anestesia", "(914) 666-8866"), ("Expedientes médicos", "(212) 605-3712"),
               ("Experiencia del Paciente", "(212) 702-7490")],
        "bill_h": "Sus facturas después de la cirugía",
        "bill_p": "Usted o su seguro normalmente recibirán tres facturas separadas: una por el hospital, una por los servicios de su cirujano y una por la anestesia. Si tiene preguntas sobre una factura, llame al número impreso en esa factura.",
        "bill_cs": "Servicio al cliente de facturación de Northwell: <a href=\"tel:+18882144065\">(888) 214-4065</a>, de lunes a jueves de 9 a. m. a 8 p. m. y viernes de 9 a. m. a 5 p. m. Pregunte por planes de pago o ayuda financiera si no puede pagar el total.",
        "loc_h": "¿Dónde será mi cirugía?",
        "loc_p": "La mayoría de las cirugías electivas (programadas) del Dr. Kim son en <strong>Manhattan Eye, Ear &amp; Throat Hospital (MEETH)</strong>, 210 East 64th Street. A menos que le digan otra cosa, cuente con MEETH. La oficina del Dr. Kim le dirá específicamente si su cirugía será en Lenox Hill Hospital o en Northwell Greenwich Village Hospital.",
        "loc_a": "Qué esperar en MEETH", "loc_map": "Mapa de Manhattan Eye, Ear & Throat Hospital, 210 East 64th Street",
        "where_h": "Dónde opera el Dr. Kim", "where_p": "El Dr. Kim opera en tres hospitales de Northwell en Manhattan: Lenox Hill Hospital, Manhattan Eye, Ear &amp; Throat Hospital (MEETH) y Northwell Greenwich Village Hospital. La mayoría de las cirugías electivas son en MEETH, y la oficina le dirá si la suya será en otro lugar.", "where_a": "Direcciones, mapas y metro de los hospitales",
        "dir": "Cómo llegar",
        "k6": "Formularios", "h6": "Descargue los formularios",
        "forms_intro": "Si va a Northwell Preoperative Medicine, no necesita los dos primeros formularios. Si su propio médico de cabecera o un especialista hará la evaluación, imprímalos y llévelos a esa cita. Ya tienen el nombre y el número de fax del Dr. Kim, y puede escribir en ellos desde una computadora. Los formularios están en inglés.",
        "forms": [
            ("preop-history-physical.pdf", "Historia clínica y examen físico antes de la cirugía", "Solo si no usa Northwell Preoperative Medicine. Para que lo complete su médico (2 páginas)."),
            ("preop-testing-orders.pdf", "Órdenes de pruebas antes de la cirugía", "Solo si no usa Northwell Preoperative Medicine. Indica qué pruebas puede necesitar."),
            ("preop-glp1-medications.pdf", "Medicamentos GLP-1: cuándo suspenderlos", "Tabla de Northwell Health Anesthesia."),
            ("preop-sglt2-medications.pdf", "Inhibidores de SGLT-2: cuándo suspenderlos", "Tabla de Northwell Health Anesthesia."),
            ("anesthesia-day-of-procedure.pdf", "El día de su procedimiento: anestesia", "Hoja informativa de Northwell Health Anesthesia."),
        ],
        "pdf": "PDF",
        "after_h": "Después de la cirugía",
        "after": "Vea las guías de recuperación de su procedimiento y cómo cuidar su vendaje, férula o yeso.",
        "after_link": "Guías de recuperación",
        "note": "Esta página ofrece información general. Siga las instrucciones específicas que reciba de la oficina del Dr. Kim, del hospital y de su equipo de anestesia.",
    },
}


def tel(p):
    return "tel:+1" + "".join(ch for ch in p if ch.isdigit())


def maps(q):
    return "https://www.google.com/maps/search/?api=1&amp;query=" + q.replace(" ", "+")


def table(rows, th, lang):
    import ko_before_surgery as kb
    i = 2 if lang == "en" else 3
    ES = {"(extended release)": "(liberación prolongada)", "(immediate release)": "(liberación inmediata)", "(injection)": "(inyección)",
          "(pill)": "(pastilla)", "(and with metformin)": "(y con metformina)", "(and combinations)": "(y combinaciones)"}
    def tr(g):
        for k, v in {"es": ES, "ko": kb.GENERIC}.get(lang, {}).items():
            g = g.replace(k, v)
        return g
    body = "".join(f"<tr><td>{html.escape(tr(g))}</td><td>{html.escape(b)}</td><td><strong>{kb.STOP[r[2]] if lang == 'ko' else r[i]}</strong></td></tr>" for r in rows for g, b in [(r[0], r[1])])
    return (f'<div class="bs-table"><table><thead><tr><th>{th[0]}</th><th>{th[1]}</th><th>{th[2]}</th></tr></thead>'
            f"<tbody>{body}</tbody></table></div>")



def _svg(inner):
    return ('<svg width="28" height="28" viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{inner}</svg>')


DAY_ICON = [  # one per "day" card, in order
    _svg('<path d="M11 4l-7 4 3 6 3-1.5V28h12V12.5l3 1.5 3-6-7-4c0 2.5-2 4-5 4s-5-1.5-5-4z"/>'),
    _svg('<path d="M8 4v8a6 6 0 0 0 12 0V4"/><path d="M6 4h4M18 4h4"/><path d="M14 18v3a6 6 0 0 0 12 0v-3"/><circle cx="26" cy="15" r="3"/>'),
    _svg('<path d="M25 3l4 4M27 5l-4 4"/><path d="M23 9L10 22l-4-4L19 5z"/><path d="M8 20l-4 4"/><path d="M15 11l2 2M12 14l2 2"/>'),
    _svg('<path d="M3 8v18M3 21h26v5M29 21v-4a4 4 0 0 0-4-4H13v8"/><circle cx="8" cy="16" r="3"/>'),
]
FLOW_ICON = [  # one per MEETH step
    _svg('<path d="M8 4h5l2 6-3 2a16 16 0 0 0 8 8l2-3 6 2v5a3 3 0 0 1-3 3C14 27 5 18 5 7a3 3 0 0 1 3-3z"/>'),
    _svg('<rect x="5" y="9" width="22" height="19" rx="1"/><path d="M13 28v-6h6v6"/><path d="M16 12v6M13 15h6"/><path d="M10 9V5h12v4"/>'),
    _svg('<rect x="7" y="6" width="18" height="22" rx="2"/><path d="M12 6V4h8v2"/><path d="M11 13h10M11 18h10M11 23h6"/>'),
    _svg('<path d="M6 15a10 10 0 0 1 20 0z"/><path d="M16 5V2"/><path d="M10 20l-2 4M16 20v5M22 20l2 4"/>'),
    _svg('<rect x="3" y="6" width="26" height="18" rx="2"/><path d="M6 15h5l2-4 3 8 2-4h8"/><path d="M12 28h8"/>'),
    _svg('<path d="M4 15L16 5l12 10"/><path d="M7 13v14h18V13"/><path d="M13 27v-7h6v7"/>'),
]
MOON_ICON = _svg('<path d="M24 19A10 10 0 0 1 13 6a11 11 0 1 0 11 13z"/><path d="M22 6h5l-5 5h5"/>')
HOSP_ICON = _svg('<path d="M4 28h24"/><rect x="7" y="8" width="18" height="20"/><path d="M16 11v6M13 14h6"/><path d="M11 21h2M19 21h2M11 25h2M19 25h2"/>')

def build(header, footer, plaus):
    import ko_before_surgery
    C["ko"] = ko_before_surgery.KO  # Korean text lives in _src/ko_before_surgery.py
    import build_guides as bg
    written = []
    import ko_before_surgery as kb
    for lang, c in C.items():
        other = "es" if lang == "en" else "en"  # any other version works for the switcher
        alt = C[other]["path"]
        steps = "".join(
            f'<li><label class="bs-box"><input type="checkbox" aria-label="{html.escape(t)}"><span></span></label>'
            f'<div><span class="bs-when">{html.escape(w)}</span><h3><span class="bs-n">{i + 1}.</span> {html.escape(t)}</h3><p>{p}</p>'
            + (f'<a class="textlink" href="{a}">{l} &rarr;</a>' if a else "") + '</div></li>'
            for i, (t, w, p, a, l) in enumerate(c["steps"]))
        timing = "".join(f"<li>{t}</li>" for t in c["timing"])
        esc = "".join(
            f'<div class="im-card"><h3>{html.escape(n)}</h3><p class="bs-p">{html.escape(kb.ESC_NOTES[j] if lang == "ko" else note[0 if lang == "en" else 1])}</p>'
            f'<div class="im-act"><a class="im-call plausible-event-name=Escort+Call" href="{tel(p)}">{c["call"]} {p}</a>'
            f'<a class="im-dir" href="{u}" target="_blank" rel="noopener">{c["site"]} &#8599;</a></div></div>'
            for j, (n, p, note, u) in enumerate(ESCORTS))
        day = "".join(f'<div class="bs-dcard"><span class="bs-ic">{DAY_ICON[i]}</span><div><h3>{html.escape(h)}</h3><p>{html.escape(p)}</p></div></div>'
                      for i, (h, p) in enumerate(c["day"]))
        meeth = "".join(f'<li><span class="bs-ic">{FLOW_ICON[i]}</span><div><span class="bs-fstep">{c["step"]} {i + 1}</span><h4>{html.escape(h)}</h4><p>{html.escape(p)}</p></div></li>'
                        for i, (h, p) in enumerate(c["meeth"]))
        phones = "".join(f'<li><span>{html.escape(n)}</span><a href="{tel(p)}">{p}</a></li>' for n, p in c["ph"])
        forms = "".join(
            f'<a class="bs-form" href="{PDF}{f}" target="_blank" rel="noopener"><span class="bs-pdf">{c["pdf"]}</span>'
            f'<span><b>{html.escape(t)}</b><small>{html.escape(d)}</small></span><span class="arr">&#8599;</span></a>'
            for f, t, d in c["forms"])
        rec = bg.url("recovery", "", lang)
        body = f"""  <section class="page-hero guide-hero">
    <div class="wrap">
      <div class="guide-top"><p class="eyebrow">{c["eyebrow"]}</p>{bg.lang_switch(lang, alt)}</div>
      <h1>{c["h1"]}</h1>
      <p>{html.escape(c["lede"])}</p>
      <div class="cta-row"><a class="btn btn-light plausible-event-name=PreOp+Call" href="tel:+18446337736">{c["pom_btn"]} <span class="arr">&#8599;</span></a><a class="btn btn-ghost" href="#forms">{c["dl_btn"]} <span class="arr">&darr;</span></a></div>
    </div>
  </section>
  <section class="bs-loc">
    <div class="wrap"><div class="bs-locrow"><div class="bs-locnote"><span class="bs-hic">{HOSP_ICON}</span><div><h2>{c["loc_h"]}</h2><p>{c["loc_p"]}</p><a class="textlink" href="#meeth">{c["loc_a"]} &darr;</a></div></div>
      <div class="loc-map bs-locmap"><iframe src="https://www.google.com/maps?q=Manhattan+Eye+Ear+and+Throat+Hospital+210+E+64th+St+New+York+NY+10065&amp;z=15&amp;output=embed" title="{c["loc_map"]}" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe></div></div></div>
  </section>
  <section class="block" id="clearance">
    <div class="wrap">
      <p class="kicker"><b>01</b> / {c["k2"]}</p>
      <h2>{html.escape(c["h2"])}</h2>
      <p class="intro">{html.escape(c["h2_intro"])}</p>
      <div class="bs-clinic">
        <div class="bs-clinic-text"><span class="bs-badge">{c["rec"]}</span><span class="im-net">Northwell Health Physician Partners</span><h3>{c["pom_h"]}</h3><p class="bs-p">{html.escape(c["pom"])}</p>
          <address>{html.escape(c["pom_addr"])}</address>
          <p class="bs-subway"><b>{c["sub_h"]}</b><br>{c["sub"]}</p>
          <div class="im-act"><a class="im-call plausible-event-name=PreOp+Call" href="{tel(c["pom_phone"])}">{c["call"]} {c["pom_phone"]}</a><span class="im-dir">{c["pom_vanity"]}</span>
          <a class="im-dir" href="{maps("261 E 78th St New York NY 10075")}" target="_blank" rel="noopener">{c["dir"]} &#8599;</a></div></div>
        <div class="loc-map bs-map"><iframe src="https://www.google.com/maps?q=261+E+78th+St+New+York+NY+10075&amp;z=15&amp;output=embed" title="{c["pom_map"]}" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe></div>
      </div>
      <div class="bs-own"><h3>{c["pcp_h"]}</h3><p class="bs-p">{html.escape(c["pcp"])}</p>
        <div class="bs-own-grid"><div><h4>{c["timing_h"]}</h4><ul>{timing}</ul></div>
        <div class="bs-own-act"><a class="btn btn-outline" href="#forms">{c["dl_btn"]} <span class="arr">&darr;</span></a></div></div></div>
    </div>
  </section>
  <section class="block alt" id="medications">
    <div class="wrap">
      <p class="kicker"><b>02</b> / {c["k3"]}</p>
      <h2>{html.escape(c["h3"])}</h2>
      <p class="intro">{html.escape(c["med_intro"])}</p>
      <h3 class="bs-th">{c["glp1_h"]}</h3>{table(GLP1, c["th"], lang)}
      <h3 class="bs-th">{c["sglt2_h"]}</h3>{table(SGLT2, c["th"], lang)}
      <p class="guide-note">{c["med_note"]}</p>
      <div class="fx-er" role="note"><h3>{c["bt_h"]}</h3><p>{html.escape(c["bt"])}</p></div>
    </div>
  </section>
  <section class="block" id="ride">
    <div class="wrap">
      <p class="kicker"><b>03</b> / {c["k4"]}</p>
      <h2>{html.escape(c["h4"])}</h2>
      <p class="intro">{html.escape(c["ride"])}</p>
      <div class="im-grid three">{esc}</div>
      <p class="guide-note">{html.escape(c["esc_note"])}</p>
    </div>
  </section>
  <section class="block alt" id="day">
    <div class="wrap">
      <p class="kicker"><b>04</b> / {c["k5"]}</p>
      <h2>{html.escape(c["h5"])}</h2>
      <div class="bs-days">{day}</div>
      <div class="bs-nc" id="no-call" role="note"><span class="bs-nc-i">{MOON_ICON}</span><div><h3>{c["nc_h"]}</h3><p>{c["nc"]}</p></div></div>
      <div class="bs-hosp" id="meeth"><div class="bs-hosp-top"><span class="bs-hic">{HOSP_ICON}</span><div><span class="bs-badge">{c["meeth_tag"]}</span><h3>{c["meeth_h"]}</h3></div></div><p class="bs-p">{c["meeth_p"]}</p>
        <address>{c["meeth_addr"]}</address>
        <ol class="bs-flow">{meeth}</ol>
        <div class="bs-phones"><h4>{c["ph_h"]}</h4><ul>{phones}</ul></div>
        <div class="im-act"><a class="im-dir" href="{maps("210 E 64th St New York NY 10065")}" target="_blank" rel="noopener">{c["dir"]} &#8599;</a><a class="im-dir" href="https://meeth.northwell.edu/sites/northwell.edu/files/2023-03/frequently-asked-questions-MEETH.pdf" target="_blank" rel="noopener">{c["meeth_faq"]} &#8599;</a></div></div>
      <div class="bs-bill"><h3>{c["bill_h"]}</h3><p>{html.escape(c["bill_p"])}</p><p>{c["bill_cs"]}</p></div>
      <div class="bs-where"><h3>{c["where_h"]}</h3><p>{c["where_p"]} <a class="textlink" href="/contact.html#hospitals">{c["where_a"]} &rarr;</a></p></div>
    </div>
  </section>
  <section class="block" id="forms">
    <div class="wrap">
      <p class="kicker"><b>05</b> / {c["k6"]}</p>
      <h2>{html.escape(c["h6"])}</h2>
      <p class="intro">{html.escape(c["forms_intro"])}</p>
      <div class="bs-forms">{forms}</div>
      <div class="side-box bs-after"><h4>{c["after_h"]}</h4><p>{html.escape(c["after"])}</p><p><a class="textlink" href="{rec}">{c["after_link"]} &rarr;</a></p></div>
      <p class="guide-note">{html.escape(c["note"])}</p>
    </div>
  </section>
  <section class="block alt" id="checklist">
    <div class="wrap">
      <p class="kicker"><b>06</b> / {c["k1"]}</p>
      <h2>{html.escape(c["h1s"])}</h2>
      <p class="intro">{c["check_intro"]}</p>
      <ol class="bs-check">{steps}</ol>
    </div>
  </section>"""
        ld = {"@context": "https://schema.org", "@type": "MedicalWebPage", "name": c["title"], "url": bg.BASE + c["path"],
              "inLanguage": lang, "author": {"@type": "Physician", "name": "Raymond Y. Kim, MD", "url": bg.BASE + "/"}}
        doc = bg.page(lang, c["title"], c["desc"], c["path"], alt, body, header, footer, plaus)
        doc = doc.replace("</head>", '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + "</script>\n</head>", 1)
        out = os.path.join(bg.ROOT, c["path"].lstrip("/"))
        if out.endswith("/"):
            out += "index.html"
        os.makedirs(os.path.dirname(out), exist_ok=True)
        open(out, "w", encoding="utf-8").write(doc)
        written.append(c["path"])
    return written
