"""Korean versions of the hand-edited main pages.

index.html, about.html, conditions.html, contact.html, patients.html  ->  index-ko.html, about-ko.html, ...

The English page is the source. Each English phrase below is swapped for its Korean wording, and links are
pointed at the Korean pages. If an English phrase is edited or removed, the build stops and names it, so a
Korean page never silently falls behind its English page: update the pair here, then rebuild.
Names of people, schools, hospitals, journals, insurers, streets and subway stations stay in English letters.

Run on its own (python3 _src/build_main_ko.py) or through build_guides.py, which runs it first.
"""
import glob
import os
import re

from langpick import lang_pick

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://raymondkimmd.com"
PAGES = ["index", "about", "conditions", "contact", "patients"]

HEAD = {
    "index": ("맨해튼 한인 정형외과 의사 | 손, 손목 수부외과 Raymond Y. Kim, MD",
              "뉴욕 맨해튼과 브루클린의 한인 정형외과 의사 Dr. Raymond Y. Kim. 손과 손목을 전문으로 치료합니다. 손목 골절, 손가락 골절, 손목터널 증후군, 스포츠 손상, 관절염. 예약 (718) 208-1440."),
    "about": ("Dr. Raymond Y. Kim 소개 | 맨해튼 한인 정형외과 의사, 손, 손목 수부외과",
              "맨해튼과 브루클린에서 진료하는 한인 정형외과 의사. Northwell Health Lenox Hill Hospital의 수부 및 상지 전임의 과정을 수료한 수부외과 전문의 Dr. Raymond Y. Kim의 약력, 학력과 수련, 수상, 연구."),
    "conditions": ("손과 손목 골절, 스포츠 손상, 손목터널 증후군 | 뉴욕 맨해튼 손, 손목 수부외과 전문의 Raymond Y. Kim, MD",
                   "손목 골절, 주상골과 손가락 골절, 스키어 엄지, 인대 파열, 손목터널 증후군, 엄지 관절염, 드퀘르벵 건초염. 맨해튼과 브루클린의 수부외과 전문의 Dr. Raymond Y. Kim이 치료합니다."),
    "contact": ("맨해튼, 브루클린 정형외과 진료 예약과 오시는 길 | 손, 손목 Raymond Y. Kim, MD",
                "맨해튼 Columbus Circle이나 Downtown Brooklyn에서 수부외과 전문의 Dr. Raymond Y. Kim에게 진료를 예약하세요. 전화 (718) 208-1440."),
    "patients": ("환자 자료 | Raymond Y. Kim, MD",
                 "뉴욕 수부외과 전문의 Dr. Raymond Y. Kim의 수술 후 안내, 수부 재활 프로토콜, 수술 관련 자주 묻는 질문."),
}

# Header and footer: on every page
SHARED = [
    ('<a class="skip" href="#main">Skip to content</a>', '<a class="skip" href="#main">본문으로 건너뛰기</a>'),
    ('<span class="hide-sm">Hand, Wrist, &amp; Upper Extremity Surgery &middot; New York City</span>', '<span class="hide-sm">손, 손목, 상지 수부외과 &middot; 뉴욕</span>'),
    ('Appointments <a class="plausible-event-name=Call" href="tel:+17182081440">', '예약 <a class="plausible-event-name=Call" href="tel:+17182081440">'),
    ('<span class="sub">Hand, Wrist, &amp; Upper Extremity Surgery</span>', '<span class="sub">손, 손목, 상지 수부외과</span>'),
    ('aria-expanded="false">Menu</button>', 'aria-expanded="false">메뉴</button>'),
    ('aria-label="Main"', 'aria-label="주 메뉴"'),
    ('>Home</a>', '>홈</a>'),
    ('>About<span class="caret"', '>의료진 소개<span class="caret"'),
    ('>Biography</a>', '>약력</a>'),
    ('>Education &amp; Training</a>', '>학력 및 수련</a>'),
    ('>Honors &amp; Awards</a>', '>수상 경력</a>'),
    ('>Research &amp; Affiliations</a>', '>연구 및 학회 활동</a>'),
    ('>Conditions<span class="caret"', '>진료 분야<span class="caret"'),
    ('>New Fracture? Start Here</a>', '>골절 진료 안내</a>'),
    ('<a href="conditions.html#fractures">Hand &amp; Wrist Fractures</a>', '<a href="conditions.html#fractures">손·손목 골절</a>'),
    ('<a href="conditions.html#sports">Sports Injuries</a>', '<a href="conditions.html#sports">스포츠 손상</a>'),
    ('<a href="conditions.html#nerve">Carpal &amp; Cubital Tunnel</a>', '<a href="conditions.html#nerve">손목터널·팔꿈치터널 증후군</a>'),
    ('<a href="conditions.html#arthritis">Thumb &amp; Hand Arthritis</a>', '<a href="conditions.html#arthritis">엄지·손가락 관절염</a>'),
    ('<a href="conditions.html#tendon">Tendonitis &amp; Cysts</a>', '<a href="conditions.html#tendon">건초염·결절종</a>'),
    ('<a href="conditions.html#injuries">Hand Injuries</a>', '<a href="conditions.html#injuries">손 외상</a>'),
    ('>Patient Resources<span class="caret"', '>환자 안내<span class="caret"'),
    ('<span class="dd-head">Your Visit &amp; Forms</span>', '<span class="dd-head">진료 안내</span>'),
    ('<a href="patient-resources/first-visit/">Before Your First Visit</a>', '<a href="patient-resources/first-visit/">초진 안내</a>'),
    ('<a href="patients.html#faq">Frequently Asked Questions</a>', '<a href="patients.html#faq">자주 묻는 질문</a>'),
    ('<a href="forms/">Patient Forms</a>', '<a href="forms/" lang="en">진료 서류 (영어)</a>'),
    ('<span class="dd-head">Conditions &amp; Non-Surgical Care</span>', '<span class="dd-head">질환·비수술 치료</span>'),
    ('>Condition Guides</a>', '>질환정보</a>'),
    ('<a href="patient-resources/exercises/">Home Exercises</a>', '<a href="patient-resources/exercises/">가정 운동</a>'),
    ('>Braces &amp; Splints</a>', '>보조기·부목</a>'),
    ('<a href="patients.html#therapy">Hand Therapy Protocols</a>', '<a href="patients.html#therapy">수부 재활 프로토콜</a>'),
    ('>Find a Hand Therapist</a>', '>수부 재활치료사 찾기</a>'),
    ('>X-Ray &amp; MRI Locations</a>', '>X-ray·MRI 검사 기관</a>'),
    ('<span class="dd-head">Surgery &amp; Recovery</span>', '<span class="dd-head">수술·회복</span>'),
    ('<a href="patient-resources/before-surgery/">Before Your Surgery</a>', '<a href="patient-resources/before-surgery/">수술 전 안내</a>'),
    ('<a href="patient-resources/recovery/">After Surgery &amp; Self-Care</a>', '<a href="patient-resources/recovery/">수술 후 관리</a>'),
    ('>Locations<span class="caret"', '>예약·오시는 길<span class="caret"'),
    ('>Book an Appointment</a>', '>진료 예약</a>'),
    ('<a href="contact.html#offices">Offices</a>', '<a href="contact.html#offices">오피스</a>'),
    ('<a href="contact.html#hospitals">Surgical Locations</a>', '<a href="contact.html#hospitals">수술 병원</a>'),
    ('<small>Before Your</small>First Visit', '<small>처음 오시나요?</small>첫 진료 안내'),
    ('<small>Before Your</small>Surgery', '<small>수술 예정이신가요?</small>수술 전 안내'),
    ('>Book an appointment <span class="arr">', '>예약하기 <span class="arr">'),
    # footer
    ('Lenox Hill Hospital, Northwell Health<br>New York City</p>', 'Lenox Hill Hospital, Northwell Health<br>뉴욕</p>'),
    ('<h5>Explore</h5>', '<h5>둘러보기</h5>'),
    ('>About Dr. Kim</a></li>', '>Dr. Kim 소개</a></li>'),
    ('>Conditions Treated</a></li>', '>진료 분야</a></li>'),
    ('<li><a href="patients.html">Patient Resources</a></li>', '<li><a href="patients.html">환자 안내</a></li>'),
    ('<li><a href="contact.html">Locations</a></li>', '<li><a href="contact.html">예약·오시는 길</a></li>'),
    ('<h5>Offices</h5>', '<h5>오피스</h5>'),
    ('<h5>Contact</h5>', '<h5>연락처</h5>'),
    ('<li>Fax (646) 362-3000</li>', '<li>팩스 (646) 362-3000</li>'),
    ('>Northwell profile &#8599;</a>', '>Northwell 프로필 (영어) &#8599;</a>'),
    ('<h5>Professional Memberships</h5>', '<h5>소속 학회</h5>'),
    ('This site is meant to help patients learn about hand and wrist conditions. It is not a substitute for an exam, and reading it does not make you a patient of Dr. Kim. Please do not submit health information here. For an emergency, call 911.',
     '이 사이트는 환자분들께 손과 손목 질환에 대한 정보를 드리기 위한 것입니다. 진찰을 대신할 수 없으며, 사이트를 이용하신다고 해서 Dr. Kim과 환자-의사 관계가 성립하지는 않습니다. 이 사이트로 건강 정보를 보내지 마세요. 응급 상황에는 911로 전화하세요.'),
    ('Raymond Y. Kim, MD. All rights reserved.', 'Raymond Y. Kim, MD. All rights reserved.'),
]

# Blocks shared by more than one page (home + contact): offices, hospitals, the imaging notice
LOCATIONS = [
    (' / Manhattan &amp; Brooklyn</p>', ' / 맨해튼 &amp; 브루클린</p>'),
    ('<span class="tag">Manhattan Office</span>', '<span class="tag">맨해튼 오피스</span>'),
    ('<span class="tag">Brooklyn Office</span>', '<span class="tag">브루클린 오피스</span>'),
    ('<span class="tag">Manhattan</span>', '<span class="tag">맨해튼</span>'),
    ('<span class="tag">Brooklyn</span>', '<span class="tag">브루클린</span>'),
    ('<span class="days">Tuesdays</span>', '<span class="days">화요일</span>'),
    ('<span class="days">Mondays, Wednesdays, Thursdays</span>', '<span class="days">월요일, 수요일, 목요일</span>'),
    ('<span class="subway"><b>Subway</b>', '<span class="subway"><b>지하철 이용 시</b>'),
    ('Get directions &#8599;', '길 찾기 &#8599;'),
    ('Surgical Locations</h3>', '수술 장소</h3>'),
    ('Offices</h3>', '오피스</h3>'),
    ('Dr. Kim operates at three Northwell hospitals in Manhattan, and many of his surgeries are at Manhattan Eye, Ear &amp; Throat Hospital (MEETH).',
     'Dr. Kim은 맨해튼의 Northwell 병원 세 곳에서 수술하며, 많은 수술을 Manhattan Eye, Ear &amp; Throat Hospital (MEETH)에서 합니다.'),
    ('Yes, the name says eye, ear, and throat, but no one will be checking your ears. MEETH does a lot of orthopedic surgery and is very well equipped for it.',
     '병원 이름에 눈, 귀, 목이 들어가지만 걱정하지 마세요. 귀 검사는 하지 않습니다. MEETH는 정형외과 수술을 많이 하는 병원으로, 수술 장비도 아주 잘 갖추고 있습니다.'),
    ('<b>New patient? Read this before your first visit.</b><span>Four quick steps for a smooth first appointment: your outside images, insurance and referrals, and what to write down.</span></span><span class="fv-cta-b">Before Your First Visit <span',
     '<b>처음 오시나요? 진료 전에 꼭 읽어 주세요.</b><span>첫 진료를 위한 간단한 네 단계: 다른 곳에서 찍은 영상, 보험과 의뢰서, 미리 적어 오실 내용.</span></span><span class="fv-cta-b">초진 안내 <span'),
    ('Bring a photo ID, your insurance card, and a list of your medications. Please arrive 15 minutes early.',
     '사진이 있는 신분증, 보험 카드, 복용 중인 약 목록을 가져오세요. 진료 15분 전까지 내원해 주세요.'),
    ('<strong>Please bring your outside imaging and records.</strong>', '<strong>다른 곳에서 받은 영상 검사와 기록을 꼭 가져와 주세요.</strong>'),
    ('<p>Patients are often told by another office that their images and reports will be visible to Dr. Kim. He can view imaging done at a Northwell facility or at Lenox Hill Radiology directly. <b>Records from outside hospitals, imaging centers, and doctors&rsquo; offices often do not come through completely.</b></p>',
     '<p>다른 병원에서 "Dr. Kim이 영상과 판독 결과를 볼 수 있다"는 안내를 받고 오시는 분이 많습니다. Northwell 시설이나 Lenox Hill Radiology에서 찍은 영상은 Dr. Kim이 바로 볼 수 있습니다. <b>하지만 그 밖의 병원, 영상 센터, 의원의 기록은 제대로 전달되지 않는 경우가 많습니다.</b></p>'),
    ('<p><b>If you have had X-rays, MRIs, CT scans, nerve tests, or visits with another provider for this problem, please bring a disc (CD) of the images and copies of the reports, or have them faxed to (646) 362-3000 before your visit.</b> This is the surest way to avoid delays in your care.</p>',
     '<p><b>같은 증상으로 X-ray, MRI, CT, 신경 검사를 받으셨거나 다른 의사에게 진료받으신 적이 있다면, 영상 CD와 판독지 사본을 가져오세요. 또는 방문 전에 (646) 362-3000으로 팩스를 보내 달라고 하세요.</b> 치료가 늦어지지 않게 하는 가장 확실한 방법입니다.</p>'),
    ('<p><b>Please bring the images themselves, not just the reports.</b> Dr. Kim prefers to personally review and interpret your images, because a written report reflects one reader&rsquo;s interpretation. In some cases, imaging may still need to be repeated, especially to check for changes over time. <b>Both of Dr. Kim&rsquo;s offices, at Columbus Circle and in Downtown Brooklyn, have X-ray on site, so X-rays can be taken or repeated right at your visit.</b></p>',
     '<p><b>판독지뿐 아니라 영상도 함께 가져와 주세요.</b> 판독지는 한 사람의 해석이므로 Dr. Kim은 영상을 직접 보고 판단합니다. 특히 시간에 따른 변화를 확인해야 할 때는 영상 검사를 다시 해야 할 수도 있습니다. <b>Columbus Circle과 Downtown Brooklyn의 Dr. Kim 오피스 두 곳 모두 X-ray 장비가 있어서, 진료 당일 바로 X-ray를 찍거나 다시 찍을 수 있습니다.</b></p>'),
    ('<h2>Schedule an Appointment</h2>', '<h2>진료 예약</h2>'),
    ('New patients and physician referrals are welcome. Most major insurance plans accepted.', '신규 환자와 타 병원 의뢰 환자 모두 진료합니다. 대부분의 주요 보험이 적용됩니다.'),
    ('New patients and physician referrals are welcome.', '신규 환자와 타 병원 의뢰 환자 모두 진료합니다.'),
    ('>Call (718) 208-1440</a>', '>(718) 208-1440으로 전화</a>'),
]

PAGE = {
    "index": [
        ('<p class="eyebrow">Manhattan &amp; Brooklyn</p>', '<p class="eyebrow">맨해튼 &amp; 브루클린 한인 정형외과 의사</p>'),
        ('<h1>Hand, Wrist, &amp;<br>Upper Extremity<br><em>Surgeon</em></h1>', '<h1>손, 손목, 상지<br><em>수부외과 전문의</em></h1>'),
        ('Expert care for hand and wrist fractures, sports injuries of the upper extremity, carpal and cubital tunnel syndrome, and arthritis of the thumb, fingers, and wrist. Every treatment plan is focused on getting you back to work and the activities you love.',
         '손과 손목 골절, 상지 스포츠 손상, 손목터널 증후군과 팔꿈치터널 증후군, 엄지, 손가락, 손목 관절염을 전문적으로 치료합니다. 환자분이 일과 좋아하는 활동으로 돌아가실 수 있도록 치료 계획을 세웁니다.'),
        ('<span>Fellowship-trained hand surgeon &middot; Northwell Health Lenox Hill Hospital<br>Assistant Professor, Zucker School of Medicine at Hofstra/Northwell</span>',
         '<span>정형외과 전문의 / 수부 및 상지 전임의(펠로우) 수료 &middot; Northwell Health Lenox Hill Hospital<br>Zucker School of Medicine at Hofstra/Northwell 조교수</span>'),
        ('>Explore specialties <span', '>진료 분야 보기 <span'),
        ('alt="Dr. Raymond Y. Kim, hand and upper extremity surgeon"', 'alt="Dr. Raymond Y. Kim, 손 및 상지 수부외과 전문의"'),
        ('<p class="strip-label">Hospital &amp; Training</p>', '<p class="strip-label">병원 및 수련</p>'),
        ('<span>Attending Surgeon, Northwell Health</span>', '<span>현) 전문의, Northwell Health</span>'),
        ('<span>Hand &amp; Upper Extremity Fellowship</span>', '<span>수부 및 상지 전임의(펠로우)</span>'),
        ('<span>Orthopaedic Surgery Residency</span>', '<span>정형외과 전공의 수련</span>'),
        ('<span>Bachelor of Science</span><span>Master of Science</span>', '<span>학사 (BS)</span><span>석사 (MS)</span>'),
        ('<b>01</b> / Patient Stories', '<b>01</b> / 환자 후기'),
        ('<h2>What patients <em>are saying</em></h2>', '<h2>환자분들의 <em>이야기</em></h2>'),
        ('<small>6 Google reviews</small>', '<small>Google 후기 6개</small>'),
        ('<small>12 verified reviews</small>', '<small>인증된 후기 12개</small>'),
        ('<small>6 reviews</small>', '<small>후기 6개</small>'),
        ('<small>8 U.S. News reviews</small>', '<small>U.S. News 후기 8개</small>'),
        ('Ratings and reviews up to date as of December 16, 2026.', '평점과 후기는 2026년 12월 16일 기준입니다.'),
        ('U.S. News patient awards &#8599;', 'U.S. News 환자 평가 배지 &#8599;'),
        ('Patients&rsquo; Top Choice</li>', '환자들의 최고 선택</li>'),
        ('Patients Recommend</li>', '환자들이 추천하는 의사</li>'),
        ('Listens Attentively</li>', '잘 경청하는 의사</li>'),
        ('Clearly Explains</li>', '알기 쉽게 설명하는 의사</li>'),
        ('Performs Thorough Exams</li>', '꼼꼼하게 진찰하는 의사</li>'),
        ('Great Bedside Manner</li>', '친절하게 진료하는 의사</li>'),
        ('<blockquote>', '<blockquote lang="en">'),
        ('<cite>Wrist fracture surgery patient, Healthgrades</cite>', '<cite>손목 골절 수술 환자, Healthgrades</cite>'),
        ('<cite>Wrist surgery patient, Healthgrades</cite>', '<cite>손목 수술 환자, Healthgrades</cite>'),
        ('<cite>Hand surgery patient, Healthgrades</cite>', '<cite>손 수술 환자, Healthgrades</cite>'),
        (', Google review</cite>', ', Google 후기</cite>'),
        (', verified patient, Zocdoc</cite>', ', 인증된 환자, Zocdoc</cite>'),
        ('<cite>Verified patient, Zocdoc</cite>', '<cite>인증된 환자, Zocdoc</cite>'),
        ('<p class="rev-note">Excerpts from public reviews on ', '<p class="rev-note">'),
        ('>Zocdoc</a>, and <a', '>Zocdoc</a>, <a'),
        ('>Healthgrades</a>. Reviewer names shortened to initials for privacy.</p>',
         '>Healthgrades</a>에 공개된 후기의 일부를 영어 원문 그대로 실었습니다. 개인정보 보호를 위해 작성자 이름은 머리글자로 줄였습니다.</p>'),
        ('<b>02</b> / Specialties', '<b>02</b> / 진료 분야'),
        ('<h2>Conditions Treated</h2>', '<h2>치료 질환</h2>'),
        ('Every plan starts with the diagnosis and your goals: your work, your hobbies, and how quickly you need to get back to them. Most patients improve without surgery. When surgery is the right answer, it is planned around a fast, safe return to function.',
         '정확한 진단에서 시작해, 하시는 일과 취미, 언제까지 회복하셔야 하는지를 함께 고려해 치료 계획을 세웁니다. 대부분 수술 없이 좋아집니다. 수술이 필요한 경우에는 빠르고 안전하게 손을 다시 쓰실 수 있도록 계획합니다.'),
        ('<h3>Hand &amp; Wrist Fractures</h3>', '<h3>손과 손목 골절</h3>'),
        ('Distal radius (wrist), scaphoid, metacarpal, and finger (phalanx) fractures, from casting to minimally invasive fixation.',
         '원위 요골(손목), 주상골, 중수골, 손가락(지골) 골절을 깁스부터 최소 침습 고정술까지 치료합니다.'),
        ('<h3>Sports Injuries</h3>', '<h3>스포츠 손상</h3>'),
        ("Skier's thumb, wrist and finger ligament tears, jammed and dislocated fingers, and mallet finger.",
         '스키어 엄지, 손목과 손가락 인대 파열, 삔 손가락과 탈구된 손가락, 망치수지.'),
        ('<h3>Carpal &amp; Cubital Tunnel</h3>', '<h3>손목터널·팔꿈치터널 증후군</h3>'),
        ('Numbness and tingling in the hand from nerve compression at the wrist or elbow, with minimally invasive release when needed.',
         '손목이나 팔꿈치에서 신경이 눌려 손이 저리고 따끔거리는 질환입니다. 필요하면 최소 침습 수술로 신경을 풀어 줍니다.'),
        ('<h3>Thumb &amp; Hand Arthritis</h3>', '<h3>엄지와 손 관절염</h3>'),
        ('Thumb base (CMC) arthritis, finger joint arthritis, and wrist arthritis: splints, injections, and joint reconstruction.',
         '엄지 기저부(CMC), 손가락, 손목 관절염을 보조기, 주사, 관절 재건술로 치료합니다.'),
        ('<h3>Tendonitis &amp; Cysts</h3>', '<h3>건염과 결절종</h3>'),
        ("De Quervain's tenosynovitis, trigger finger, and ganglion cysts of the wrist and hand.", '드퀘르벵 건초염, 방아쇠 수지, 손목과 손의 결절종.'),
        ('<h3>Hand Injuries &amp; Lacerations</h3>', '<h3>손 외상과 열상</h3>'),
        ('Cuts, tendon injuries, and fingertip and nail bed injuries, with prompt evaluation and repair.',
         '베인 상처, 힘줄 손상, 손가락 끝과 손톱 밑 손상을 신속하게 진료하고 치료합니다.'),
        ('<b>03</b> / Featured Case', '<b>03</b> / 대표 사례'),
        ('<h2>Wrist Fracture, Before &amp; After</h2>', '<h2>손목 골절, 수술 전과 후</h2>'),
        ('A distal radius fracture is the most common broken bone in the arm. When the break is displaced, a low-profile plate on the palm side of the wrist holds the bone in its normal position so motion can start early.',
         '원위 요골 골절은 팔에서 가장 흔한 골절입니다. 뼈가 어긋난 경우 손목의 손바닥 쪽에 얇은 금속판을 대어 뼈를 제자리에 고정하면 일찍부터 손목을 움직일 수 있습니다.'),
        ('<h3>Before <span>Injury X-rays</span></h3>', '<h3>수술 전 <span>부상 직후 X-ray</span></h3>'),
        ('<h3>After <span>Volar plate fixation</span></h3>', '<h3>수술 후 <span>손바닥 쪽 금속판 고정술</span></h3>'),
        ('alt="X-ray of a broken wrist, front view"', 'alt="골절된 손목 X-ray, 정면"'),
        ('alt="X-ray of a broken wrist, side view showing the bone tilted backward"', 'alt="골절된 손목 X-ray, 뼈가 뒤로 기울어진 옆면"'),
        ('alt="Wrist X-ray after surgery with a plate and screws, front view"', 'alt="금속판과 나사로 수술한 후의 손목 X-ray, 정면"'),
        ('alt="Wrist X-ray after surgery with a plate and screws, side view"', 'alt="금속판과 나사로 수술한 후의 손목 X-ray, 옆면"'),
        ('<figcaption>Front view</figcaption>', '<figcaption>정면</figcaption>'),
        ('<figcaption>Side view</figcaption>', '<figcaption>옆면</figcaption>'),
        ('<b>Outpatient surgery</b><p>Usually done with a nerve block, and you go home the same day.</p>', '<b>당일 수술</b><p>대개 신경 차단 마취로 하며, 수술 당일 귀가합니다.</p>'),
        ('<b>Early motion</b><p>Finger motion right away and wrist motion with a hand therapist within a few weeks.</p>',
         '<b>조기 운동</b><p>손가락은 바로 움직이고, 손목은 몇 주 안에 수부 재활치료사와 함께 움직이기 시작합니다.</p>'),
        ('<b>Back to daily life</b><p>Most patients return to desk work quickly and to full activity over a few months.</p>',
         '<b>일상 복귀</b><p>사무직은 대부분 빨리 복귀하고, 몇 달에 걸쳐 평소 활동을 모두 되찾습니다.</p>'),
        ('De-identified images shown with the patient&rsquo;s permission. Individual results vary.', '환자의 동의를 받아 개인 정보를 제거하고 게시한 영상입니다. 결과는 사람마다 다릅니다.'),
        ('<b>04</b> / Education &amp; Experience', '<b>04</b> / 학력과 경력'),
        ('<h2>About Dr. Kim</h2>', '<h2>Dr. Kim 소개</h2>'),
        ('Dr. Raymond Y. Kim is a fellowship-trained orthopedic hand and upper extremity surgeon at Northwell Health Lenox Hill Hospital and an Assistant Professor of Orthopedic Surgery at the Zucker School of Medicine at Hofstra/Northwell. His clinical interests include acute hand and wrist injuries and fractures, sports-related injuries, and minimally invasive surgical techniques.',
         'Dr. Raymond Y. Kim은 수부 및 상지 전임의(펠로우) 과정을 수료한 정형외과 전문의로, Northwell Health Lenox Hill Hospital에서 진료하며 Zucker School of Medicine at Hofstra/Northwell의 정형외과 조교수입니다. 주요 관심 분야는 급성 손과 손목 손상 및 골절, 스포츠 관련 손상, 최소 침습 수술입니다.'),
        ('He believes the best outcomes come from clear explanations and shared decisions. Patients leave his office knowing what is wrong, what the options are, and what recovery will actually look like.',
         'Dr. Kim은 충분히 설명하고 환자분과 함께 결정할 때 가장 좋은 결과가 나온다고 믿습니다. 무엇이 문제인지, 어떤 치료 방법이 있는지, 회복이 실제로 어떻게 진행되는지 충분히 이해하고 돌아가실 수 있도록 설명해 드립니다.'),
        ('>More about Dr. Kim <span>', '>Dr. Kim 더 알아보기 <span>'),
        ('alt="Dr. Kim with fellow hand surgeons at a dinner"', 'alt="동료 수부외과 의사들과 저녁 식사 자리의 Dr. Kim"'),
        ('alt="Dr. Kim with his surgical team in the operating room"', 'alt="수술실에서 수술팀과 함께한 Dr. Kim"'),
        ('alt="Dr. Kim with colleagues at Bellevue Hospital in New York City"', 'alt="뉴욕 Bellevue Hospital에서 동료들과 함께한 Dr. Kim"'),
        ('<li><b>Hospital</b>', '<li><b>병원</b>'),
        ('<b>Academic</b><span>Assistant Professor, Zucker School of Medicine at Hofstra/Northwell', '<b>학술</b><span>Zucker School of Medicine at Hofstra/Northwell 조교수'),
        ('<b>Fellowship</b><span>NYU Langone Orthopedic Hospital, Hand &amp; Upper Extremity', '<b>전임의</b><span>NYU Langone Orthopedic Hospital, 수부 및 상지'),
        ('<li><b>Awards</b>', '<li><b>수상</b>'),
        ('<span class="fact-2">Top 1% scorer, AAOS Orthopaedic In-Training Examination</span>', '<span class="fact-2">AAOS Orthopaedic In-Training Examination 상위 1%</span>'),
        ('<b>Research</b><span>Published in <em>JBJS</em>, <em>JAAOS</em>, and the <em>American Journal of Sports Medicine</em>',
         '<b>연구</b><span><em>JBJS</em>, <em>JAAOS</em>, <em>American Journal of Sports Medicine</em> 등에 논문 게재'),
        ('<li><b>Societies</b>', '<li><b>학회</b>'),
        ('<b>05</b> / For Patients &amp; Therapists', '<b>05</b> / 환자와 치료사를 위한 자료'),
        ('<h2>Patient Resources</h2>', '<h2>환자 자료</h2>'),
        ('Know what to expect before and after your procedure.', '수술 전후 과정을 미리 알아보세요.'),
        ('<h3>Post-Operative Instructions</h3>', '<h3>수술 후 안내</h3>'),
        ('Dressing care, pain control, swelling, and when to call, organized by procedure.', '붕대 관리, 통증 조절, 부기, 오피스에 전화해야 하는 증상을 수술별로 정리했습니다.'),
        ('View instructions &#8594;', '안내 보기 &#8594;'),
        ('<h3>Hand Therapy Protocols</h3>', '<h3>수부 재활 프로토콜</h3>'),
        ('Rehabilitation timelines for patients and certified hand therapists.', '환자와 공인 수부 재활치료사를 위한 재활 일정입니다.'),
        ('View protocols &#8594;', '프로토콜 보기 &#8594;'),
        ('<h3>Preparing for Surgery</h3>', '<h3>수술 준비</h3>'),
        ('Anesthesia, medications, what to bring, and frequently asked questions.', '마취, 드시는 약, 준비물, 자주 묻는 질문을 정리했습니다.'),
        ('Read more &#8594;', '더 보기 &#8594;'),
        ('<h2>Locations</h2>', '<h2>오시는 길</h2>'),
        ('Two offices, with surgery at three Northwell hospitals in Manhattan.', '오피스는 두 곳이고, 수술은 맨해튼의 Northwell 병원 세 곳에서 합니다.'),
        ('<b>07</b> / Appointments', '<b>07</b> / 예약'),
        ('Book online with Northwell <span', 'Northwell에서 온라인 예약 (영어) <span'),
        ('Book on Zocdoc <span', 'Zocdoc에서 예약 (영어) <span'),
        ('<p class="ins-h">Before your visit</p>', '<p class="ins-h">방문 전에</p>'),
        ('<span class="phone">Referring physicians: fax (646) 362-3000</span>', '<span class="phone">진료의뢰(의료진용): 팩스 (646) 362-3000</span>'),
        ('<p class="ins-h" id="ins-h">Insurance</p>', '<p class="ins-h" id="ins-h">보험</p>'),
        ('<small>formerly Empire BCBS</small>', '<small>구 Empire BCBS</small>'),
        ('Dr. Kim accepts Medicare and most commercial insurance plans.', 'Medicare와 대부분의 민간 보험이 적용됩니다.'),
        ('Coverage can vary by plan, even within the same insurance company. Please confirm with your insurance provider if you have any questions or concerns.',
         '같은 보험사라도 플랜에 따라 보장 내용이 다를 수 있습니다. 궁금한 점이 있으시면 보험사에 확인하세요.'),
    ],
    "about": [
        ('<p class="eyebrow">About</p>', '<p class="eyebrow">맨해튼 &amp; 브루클린 한인 정형외과 의사</p>'),
        ('<p>Fellowship-trained orthopaedic hand and upper extremity surgeon at Northwell Health Lenox Hill Hospital. Assistant Professor of Orthopaedic Surgery, Zucker School of Medicine at Hofstra/Northwell.</p>',
         '<p>정형외과 전문의 / 수부 및 상지 전임의(펠로우) 수료, Northwell Health Lenox Hill Hospital. Zucker School of Medicine at Hofstra/Northwell 정형외과 조교수.<br>주관심분야: 손과 손목 골절 및 외상, 스포츠 손상, 최소 침습 수술</p>'),
        ('<b>01</b> / Biography', '<b>01</b> / 약력'),
        ('<h2>Hand and wrist care, <em>from injury to recovery</em></h2>', '<h2>손과 손목 치료, <em>부상부터 회복까지</em></h2>'),
        ('Dr. Raymond Y. Kim is a fellowship-trained orthopedic hand and upper extremity surgeon at Northwell Health Lenox Hill Hospital and an Assistant Professor of Orthopedic Surgery at the Zucker School of Medicine at Hofstra/Northwell. He specializes in comprehensive care of the hand, wrist, forearm, and elbow, with particular interests in acute traumatic injuries and fractures, sports-related injuries, and minimally invasive surgical techniques.',
         'Dr. Raymond Y. Kim은 수부 및 상지 전임의(펠로우) 과정을 수료한 정형외과 전문의로, Northwell Health Lenox Hill Hospital에서 진료하며 Zucker School of Medicine at Hofstra/Northwell의 정형외과 조교수입니다. 손, 손목, 아래팔, 팔꿈치를 종합적으로 치료하며, 특히 급성 외상과 골절, 스포츠 관련 손상, 최소 침습 수술에 관심을 두고 있습니다.'),
        ('Dr. Kim graduated from the University of Notre Dame and earned his medical degree from Penn State College of Medicine, where he was inducted into both the Alpha Omega Alpha (AOA) Medical Honor Society and the Gold Humanism Honor Society. He completed his orthopedic surgery residency at Penn State Milton S. Hershey Medical Center before pursuing advanced fellowship training in complex hand and upper extremity surgery at NYU Langone Orthopedic Hospital.',
         'Dr. Kim은 University of Notre Dame을 졸업하고 Penn State College of Medicine에서 의학 학위를 받았으며, 재학 중 Alpha Omega Alpha (AOA) Medical Honor Society와 Gold Humanism Honor Society에 모두 선정되었습니다. Penn State Milton S. Hershey Medical Center에서 정형외과 전공의 수련을 마친 뒤, NYU Langone Orthopedic Hospital에서 복잡한 손 및 상지 수술 전임의(펠로우) 과정을 수료했습니다.'),
        ('<b>02</b> / Education &amp; Training', '<b>02</b> / 학력 및 수련'),
        ('<h2>Where Dr. Kim <em>trained</em></h2>', '<h2>Dr. Kim의 <em>수련 과정</em></h2>'),
        ('<span>Attending Surgeon, Orthopaedic Hand and Upper Extremity Surgery</span>', '<span>현) 정형외과 수부 및 상지 전문의</span>'),
        ('<span>Hand &amp; Upper Extremity</span><small>Fellowship</small>', '<span>수부 및 상지</span><small>전임의(펠로우)</small>'),
        ('<span>Orthopaedic Surgery</span><small>Residency</small>', '<span>정형외과</span><small>전공의 수련</small>'),
        ('<span>Doctor of Medicine</span><small>Medical School</small>', '<span>의학 학위 (MD)</span><small>의과대학</small>'),
        ('<small>Undergraduate &amp; Graduate</small>', '<small>학부 및 대학원</small>'),
        ('<b>03</b> / Recognition', '<b>03</b> / 수상 경력'),
        ('<h2>Honors &amp; <em>Awards</em></h2>', '<h2>수상과 <em>영예</em></h2>'),
        ('Throughout his training and career, Dr. Kim has been recognized for both clinical excellence and compassionate patient care.',
         'Dr. Kim은 수련 시절부터 뛰어난 진료 실력과 환자를 대하는 따뜻한 마음으로 인정받아 왔습니다.'),
        ('A national honor named for a former president of the American Society for Surgery of the Hand.',
         'American Society for Surgery of the Hand(미국수부외과학회) 전 회장의 이름을 딴 전국 규모의 상입니다.'),
        ('<h3>Top 1%, Orthopaedic In-Training Examination</h3>', '<h3>Orthopaedic In-Training Examination 상위 1%</h3>'),
        ('During his training, Dr. Kim scored in the top 1% nationally (99th percentile) on the Orthopaedic In-Training Examination, the national exam taken by orthopaedic surgery residents.',
         'Dr. Kim은 수련 중 정형외과 전공의들이 치르는 전국 시험인 Orthopaedic In-Training Examination에서 전국 상위 1%(99 백분위) 성적을 거두었습니다.'),
        ('Recognizes physicians who exemplify caring for the person rather than simply treating the patient.',
         '병을 치료하는 데 그치지 않고 환자를 한 사람으로서 돌보는 의사에게 주는 상입니다.'),
        ('<span class="num">Honor Societies</span>', '<span class="num">우등생 협회</span>'),
        ('Inducted into both societies at Penn State College of Medicine.', 'Penn State College of Medicine 재학 중 두 협회에 모두 선정되었습니다.'),
        ('<b>04</b> / Academic Work', '<b>04</b> / 학술 활동'),
        ('<h2>Research</h2>', '<h2>연구</h2>'),
        ('As an academic surgeon, Dr. Kim has published extensively on hand and upper extremity surgery, with research appearing in leading orthopedic journals, including the <em>Journal of Bone and Joint Surgery</em>, the <em>Journal of the American Academy of Orthopaedic Surgeons</em>, the <em>Journal of Hand Surgery</em>, and the <em>American Journal of Sports Medicine</em>.',
         'Dr. Kim은 손과 상지 수술에 관한 논문을 다수 발표했으며, <em>Journal of Bone and Joint Surgery</em>, <em>Journal of the American Academy of Orthopaedic Surgeons</em>, <em>Journal of Hand Surgery</em>, <em>American Journal of Sports Medicine</em> 등 주요 정형외과 학술지에 연구가 실렸습니다.'),
        ('View publications on ResearchGate <span>', 'ResearchGate에서 논문 보기 (영어) <span>'),
        ('<b>05</b> / Affiliations', '<b>05</b> / 소속'),
        ('>Professional Societies</h3>', '>소속 학회</h3>'),
    ],
    "conditions": [
        ('<p class="eyebrow">Conditions &amp; Treatments</p>', '<p class="eyebrow">질환과 치료</p>'),
        ('<h1>Hand &amp; Wrist <em>Conditions</em></h1>', '<h1>손과 손목 <em>질환</em></h1>'),
        ('Care is tailored to your diagnosis, your job, and your activities. Many conditions improve with splinting, therapy, or an injection. When surgery helps, most hand operations are same-day procedures, often with the arm numbed rather than full general anesthesia.',
         '진단과 하시는 일, 평소 활동에 맞춰 치료합니다. 부목, 재활치료, 주사만으로 좋아지는 질환이 많습니다. 수술이 필요하더라도 손 수술은 대부분 당일 귀가하며, 전신 마취 대신 팔만 마취하는 경우가 많습니다.'),
        ('aria-label="Filter by category"', 'aria-label="분류별 보기"'),
        ('aria-pressed="true">All</button>', 'aria-pressed="true">전체</button>'),
        ('>Fractures</button>', '>골절</button>'),
        ('>Sports Injuries</button>', '>스포츠 손상</button>'),
        ('>Carpal &amp; Cubital Tunnel</button>', '>손목터널·팔꿈치터널 증후군</button>'),
        ('>Arthritis</button>', '>관절염</button>'),
        ('>Tendonitis &amp; Cysts</button>', '>건염과 결절종</button>'),
        ('>Hand Injuries</button>', '>손 외상</button>'),
        ('<strong>Patient guides in English and Spanish.</strong> Plain-language guides to common conditions, plus what to expect after surgery.',
         '<strong>한국어 환자 안내.</strong> 흔한 질환과 수술 후 회복 과정을 쉬운 말로 설명합니다.'),
        ('>Condition guides</a>', '>질환정보</a>'),
        ('>After surgery &amp; self-care</a>', '>수술 후 관리</a>'),
        ('placeholder="Search a condition, e.g. wrist fracture" aria-label="Search conditions"', 'placeholder="질환 검색 (예: 손목 골절)" aria-label="질환 검색"'),
        ('<h2>Hand &amp; Wrist Fractures</h2>', '<h2>손과 손목 골절</h2>'),
        ('<h2>Sports Injuries</h2>', '<h2>스포츠 손상</h2>'),
        ('<h2>Carpal &amp; Cubital Tunnel</h2>', '<h2>손목터널·팔꿈치터널 증후군</h2>'),
        ('<h2>Thumb &amp; Hand Arthritis</h2>', '<h2>엄지와 손 관절염</h2>'),
        ('<h2>Tendonitis &amp; Cysts</h2>', '<h2>건염과 결절종</h2>'),
        ('<h2>Hand Injuries &amp; Lacerations</h2>', '<h2>손 외상과 열상</h2>'),
        ('Broke your wrist, hand, or finger and told to see a hand surgeon? <a href="fracture-care/">Here is how to get seen quickly &rarr;</a>',
         '손목, 손, 손가락이 부러져 수부외과 진료를 받으라는 안내를 받으셨나요? <a href="fracture-care/">빨리 진료받는 방법 &rarr;</a>'),
        ('>Patient guide &rarr;</a>', '>질환 안내 &rarr;</a>'),
        (">Boxer's fracture &rarr;</a>", '>복서 골절 &rarr;</a>'),
        ('<h4>Distal radius (wrist) fracture</h4><p>The most common broken bone in the arm, usually from a fall on an outstretched hand.</p>',
         '<h4>원위 요골 (손목) 골절</h4><p>팔에서 가장 흔한 골절로, 대개 손을 짚으며 넘어질 때 생깁니다.</p>'),
        ('<h4>Scaphoid fracture</h4><p>A small wrist bone that is easy to miss on X-ray and can be slow to heal.</p>',
         '<h4>주상골 골절</h4><p>손목의 작은 뼈로, 부러져도 X-ray에서 놓치기 쉽고 늦게 붙을 수 있습니다.</p>'),
        ("<h4>Metacarpal fracture</h4><p>A break in the hand bones, including the boxer's fracture of the small finger.</p>",
         '<h4>중수골 골절</h4><p>손바닥 안의 긴 뼈가 부러진 것으로, 새끼손가락 쪽에 생기는 복서 골절도 여기에 해당합니다.</p>'),
        ('<h4>Phalanx (finger) fracture</h4><p>Breaks of the finger bones that can affect alignment and motion if not treated well.</p>',
         '<h4>지골 (손가락) 골절</h4><p>손가락뼈가 부러진 것으로, 제대로 치료하지 않으면 손가락이 휘거나 잘 움직이지 않을 수 있습니다.</p>'),
        ('<h4>Thumb fractures</h4><p>Breaks of the thumb metacarpal, including Bennett and Rolando fractures.</p>',
         '<h4>엄지 골절</h4><p>엄지 중수골이 부러진 것으로, 베넷(Bennett) 골절과 롤란도(Rolando) 골절이 있습니다.</p>'),
        ('<h4>Forearm fractures</h4><p>Breaks of the radius and ulna above the wrist.</p>', '<h4>아래팔 골절</h4><p>손목 위쪽 요골과 척골의 골절입니다.</p>'),
        ('alt="Broken wrist X-ray, front view"', 'alt="골절된 손목 X-ray, 정면"'),
        ('alt="Broken wrist X-ray, side view"', 'alt="골절된 손목 X-ray, 옆면"'),
        ('alt="Wrist after plate fixation, front view"', 'alt="금속판 고정 후 손목, 정면"'),
        ('alt="Wrist after plate fixation, side view"', 'alt="금속판 고정 후 손목, 옆면"'),
        ('<figcaption>Distal radius fracture, front</figcaption>', '<figcaption>원위 요골 골절, 정면</figcaption>'),
        ('<figcaption>Distal radius fracture, side</figcaption>', '<figcaption>원위 요골 골절, 옆면</figcaption>'),
        ('<figcaption>After volar plate, front</figcaption>', '<figcaption>손바닥 쪽 금속판 고정 후, 정면</figcaption>'),
        ('<figcaption>After volar plate, side</figcaption>', '<figcaption>손바닥 쪽 금속판 고정 후, 옆면</figcaption>'),
        ("<h4>Skier's thumb (UCL tear)</h4><p>A torn ligament at the base of the thumb that weakens pinch and grip.</p>",
         '<h4>스키어 엄지 (UCL 파열)</h4><p>엄지 뿌리의 인대가 찢어져 집는 힘과 쥐는 힘이 약해집니다.</p>'),
        ('<h4>Wrist ligament tears</h4><p>Scapholunate and other ligament injuries from falls, sports, and cycling.</p>',
         '<h4>손목 인대 파열</h4><p>넘어지거나 운동, 자전거를 타다가 주상월상 인대 등 손목 인대를 다친 것입니다.</p>'),
        ('<h4>TFCC tear</h4><p>Pinky-side wrist pain from a torn cartilage and ligament complex.</p>',
         '<h4>TFCC 손상</h4><p>손목의 연골과 인대가 찢어져 새끼손가락 쪽이 아픈 부상입니다.</p>'),
        ('<h4>Jammed and dislocated fingers</h4><p>Finger joint dislocations and volar plate injuries.</p>',
         '<h4>삔 손가락과 탈구된 손가락</h4><p>손가락 관절이 빠지거나, 관절의 손바닥 쪽을 받쳐 주는 조직(volar plate)을 다친 것입니다.</p>'),
        ('<h4>Mallet finger</h4><p>A fingertip that droops after a ball strikes the end of the finger.</p>',
         '<h4>망치수지 (망치 손가락)</h4><p>손가락 끝에 공을 맞은 뒤 끝마디가 아래로 처지는 부상입니다.</p>'),
        ('<h4>Wrist sprain</h4><p>Ligament injuries that do not heal as expected deserve a closer look.</p>',
         '<h4>손목 염좌</h4><p>삔 손목이 생각만큼 낫지 않으면 인대 손상이 있는지 자세히 살펴봐야 합니다.</p>'),
        ('<h4>Carpal tunnel syndrome</h4><p>Numbness and tingling in the thumb, index, and middle fingers, often worse at night.</p>',
         '<h4>손목터널 증후군</h4><p>엄지, 검지, 중지가 저리고 따끔거리며, 밤에 더 심한 경우가 많습니다.</p>'),
        ('<h4>Cubital tunnel syndrome</h4><p>Tingling of the pinky and half of the ring finger from a pinched ulnar nerve at the elbow.</p>',
         '<h4>팔꿈치터널 증후군</h4><p>팔꿈치에서 척골 신경이 눌려 새끼손가락과 약지 절반이 저립니다.</p>'),
        ('<h4>Thumb base (CMC) arthritis</h4><p>Wear of the joint where the thumb meets the wrist, causing pain with pinching, writing, and twisting lids.</p>',
         '<h4>엄지 기저부 (CMC) 관절염</h4><p>엄지와 손목이 만나는 관절이 닳아 물건을 집거나, 글씨를 쓰거나, 뚜껑을 돌릴 때 아픕니다.</p>'),
        ('<h4>Finger joint arthritis</h4><p>Stiff, swollen, or crooked finger joints (PIP and DIP).</p>',
         '<h4>손가락 관절염</h4><p>손가락 가운데 마디(PIP)와 끝마디(DIP) 관절이 뻣뻣하거나 붓거나 휘는 질환입니다.</p>'),
        ('<h4>Osteoarthritis of the hand</h4><p>Wear-and-tear arthritis affecting multiple hand joints.</p>',
         '<h4>손의 골관절염</h4><p>손의 여러 관절에 생기는 퇴행성 관절염입니다.</p>'),
        ('<h4>Wrist arthritis</h4><p>Arthritis of the wrist, often after an old injury.</p>', '<h4>손목 관절염</h4><p>예전에 다친 손목에 생기는 경우가 많습니다.</p>'),
        ("<h4>De Quervain's tenosynovitis</h4><p>Pain on the thumb side of the wrist, common in new parents and with repetitive use.</p>",
         '<h4>드퀘르벵 건초염 (손목건초염)</h4><p>손목의 엄지 쪽이 아픈 질환으로, 어린 아기를 돌보는 부모나 손목을 반복해서 쓰는 분에게 흔합니다.</p>'),
        ('<h4>Trigger finger</h4><p>Catching or locking of a finger when bending it.</p>', '<h4>방아쇠 수지</h4><p>손가락을 구부릴 때 걸리거나, 구부러진 채 펴지지 않는 질환입니다.</p>'),
        ('<h4>Ganglion cyst</h4><p>A fluid-filled lump near the wrist or finger joints.</p>', '<h4>결절종</h4><p>손목이나 손가락 관절 근처에 생기는 물혹입니다.</p>'),
        ('<h4>Hand lacerations</h4><p>Cuts to the hand that may involve tendons or nerves.</p>', '<h4>손 열상</h4><p>손을 베인 상처로, 힘줄이나 신경까지 다쳤을 수 있습니다.</p>'),
        ('<h4>Tendon injuries</h4><p>Flexor and extensor tendon injuries that limit bending or straightening a finger.</p>',
         '<h4>힘줄 손상</h4><p>손가락을 굽히는 힘줄(굴곡건)이나 펴는 힘줄(신전건)을 다쳐 손가락을 굽히거나 펴기 어렵습니다.</p>'),
        ('<h4>Fingertip and nail bed injuries</h4><p>Crush and cut injuries to the fingertip and nail.</p>',
         '<h4>손가락 끝과 손톱 밑 손상</h4><p>손가락 끝이나 손톱이 찧이거나 베인 부상입니다.</p>'),
        ('No matching conditions. Not seeing yours? Call <a', '검색 결과가 없습니다. 찾으시는 질환이 없으면 <a'),
        ('href="tel:+17182081440">(718) 208-1440</a>.</p>', 'href="tel:+17182081440">(718) 208-1440</a>으로 전화하세요.</p>'),
        ('<h2>Schedule a Consultation</h2>', '<h2>진료 예약</h2>'),
        ('Columbus Circle on Tuesdays. Downtown Brooklyn on Mondays, Wednesdays, and Thursdays.', 'Columbus Circle은 화요일, Downtown Brooklyn은 월요일, 수요일, 목요일에 진료합니다.'),
    ],
    "contact": [
        ('<p class="eyebrow">Appointments &amp; Locations</p>', '<p class="eyebrow">예약과 오시는 길</p>'),
        ('<h1>Request an <em>Appointment</em></h1>', '<h1>진료 <em>예약</em></h1>'),
        ('<b>01</b> / Book', '<b>01</b> / 예약'),
        ('<h2>Ways to schedule</h2>', '<h2>예약 방법</h2>'),
        ('<li><b>Online</b>', '<li><b>온라인</b>'),
        ('Book with Northwell &#8599;', 'Northwell에서 예약 (영어) &#8599;'),
        ('Book on Zocdoc &#8599;', 'Zocdoc에서 예약 (영어) &#8599;'),
        ('<li><b>Phone</b>', '<li><b>전화</b>'),
        ('</a>, both offices</span>', '</a>, 두 곳 공통</span>'),
        ('<li><b>Physicians</b><span>Fax referrals to (646) 362-3000</span>', '<li><b>의뢰하시는 의료진</b><span>진료의뢰서는 팩스 (646) 362-3000으로 보내 주세요</span>'),
        ('<strong>Before your visit</strong><br>', '<strong>방문 전에</strong><br>'),
        ('Please do not send medical information through this website. For emergencies, call 911.', '이 웹사이트로는 의료 정보를 보내지 마세요. 응급 상황에는 911로 전화하세요.'),
        ('<h2>Offices &amp; Hospitals</h2>', '<h2>오피스와 수술 병원</h2>'),
        ('Same phone number for both offices: (718) 208-1440. Surgery at three Northwell hospitals in Manhattan.',
         '두 오피스 모두 전화번호는 (718) 208-1440입니다. 수술은 맨해튼의 Northwell 병원 세 곳에서 합니다.'),
    ],
    "patients": [
        ('<p class="eyebrow">For Patients &amp; Therapists</p>', '<p class="eyebrow">환자와 치료사를 위한 자료</p>'),
        ('<h1>Patient <em>Resources</em></h1>', '<h1>환자 <em>자료</em></h1>'),
        ('Instructions and protocols to help you prepare for surgery and recover well afterward.', '수술을 준비하고 수술 후 잘 회복하도록 돕는 안내와 프로토콜입니다.'),
        ('<b>01</b> / Patient Guides', '<b>01</b> / 환자 안내'),
        ('<h2>Guides in English and Spanish</h2>', '<h2>한국어 안내</h2>'),
        ('Plain-language guides to common conditions and to recovery after surgery. Your discharge paperwork and Dr. Kim&rsquo;s specific instructions always take priority.',
         '흔한 질환과 수술 후 회복 과정을 쉬운 말로 안내합니다. 퇴원 서류나 Dr. Kim에게 직접 안내받은 내용이 다르면 항상 그것을 따르세요.'),
        ('<span class="more">English &rarr;</span>', '<span class="more">보기 &rarr;</span>'),
        ('<h3>Common Hand &amp; Wrist Conditions</h3>', '<h3>흔한 손과 손목 질환</h3>'),
        ('Fractures, sports injuries, carpal and cubital tunnel, arthritis, trigger finger, and more.', '골절, 스포츠 손상, 손목터널·팔꿈치터널 증후군, 관절염, 방아쇠 수지 등.'),
        ('<h3>After Surgery &amp; Self-Care</h3>', '<h3>수술 후 관리</h3>'),
        ('Recovery timelines by procedure, cast and splint care, injections, and returning to work.', '수술별 회복 일정, 깁스와 부목 관리, 주사, 직장 복귀.'),
        ('<span class="num">With photos</span><h3>Home Exercises</h3>', '<span class="num">사진 포함</span><h3>가정 운동</h3>'),
        ('Step-by-step hand exercises, starting with tendon gliding, plus a printable handout.', '손가락 힘줄 운동부터 시작하는 단계별 손 운동과 인쇄용 안내문.'),
        ('<p class="es-line" lang="es"><a href="patient-resources/conditions/index-es.html">Guías de afecciones en español</a> &middot; <a href="patient-resources/recovery/index-es.html">Después de la cirugía y cuidado en casa</a> &middot; <a href="patient-resources/exercises/index-es.html">Ejercicios en casa</a></p>',
         '<p class="es-line"><a href="patient-resources/conditions/index.html" lang="en">Guides in English</a> &middot; <a href="patient-resources/conditions/index-es.html" lang="es">Guías en español</a></p>'),
        ('<h3 class="hub-group">Popular after-surgery guides</h3>', '<h3 class="hub-group">많이 찾는 수술 후 안내</h3>'),
        ('<span class="num">Nerve</span><h3>Carpal Tunnel Release</h3><p>Dressing, finger motion, and nerve recovery.</p>',
         '<span class="num">신경</span><h3>손목터널 증후군 수술</h3><p>붕대 관리, 손가락 운동, 신경 회복.</p>'),
        ('<span class="num">Hand</span><h3>Trigger Finger Release</h3><p>Early motion, wound care, and return to activity.</p>',
         '<span class="num">손</span><h3>방아쇠 수지 수술</h3><p>손가락 운동, 상처 관리, 일상 복귀.</p>'),
        ('<span class="num">Wrist</span><h3>Wrist Fracture Surgery</h3><p>Splint care, therapy, and lifting milestones.</p>',
         '<span class="num">손목</span><h3>손목 골절 수술</h3><p>부목 관리, 재활치료, 물건 들기 단계.</p>'),
        ('<span class="num">Arthritis</span><h3>Thumb CMC Arthroplasty</h3><p>Splint timeline and pinch and grip milestones.</p>',
         '<span class="num">관절염</span><h3>엄지 CMC 관절성형술</h3><p>부목 일정과 집기, 쥐기 회복 단계.</p>'),
        ('<span class="num">Hand</span><h3>Ganglion Cyst Removal</h3><p>Dressing, motion, and what to expect.</p>',
         '<span class="num">손</span><h3>결절종 제거 수술</h3><p>붕대 관리, 손목 운동, 회복 과정.</p>'),
        ('<span class="num">Nerve</span><h3>Cubital Tunnel Release</h3><p>Elbow motion and nerve recovery.</p>',
         '<span class="num">신경</span><h3>팔꿈치터널 증후군 수술</h3><p>팔꿈치 운동과 신경 회복.</p>'),
        ('<b>02</b> / Rehabilitation', '<b>02</b> / 재활'),
        ('<h2>Hand Therapy Protocols</h2>', '<h2>수부 재활 프로토콜</h2>'),
        ('Most hand and wrist procedures are followed by therapy with a certified hand therapist (CHT). Dr. Kim will give you a therapy prescription at your post-operative visit with the protocol your therapist should follow.',
         '손과 손목 수술 후에는 대부분 공인 수부 재활치료사(CHT)에게 재활치료를 받습니다. 수술 후 진료 때 Dr. Kim이 치료사가 따를 프로토콜이 적힌 재활 처방을 드립니다.'),
        ('<h3>For therapists</h3>', '<h3>수부 재활치료사용</h3>'),
        ('Treating one of Dr. Kim&rsquo;s patients? View and print the protocols. You will need the code from our office.',
         'Dr. Kim의 환자를 치료하고 계신가요? 재활 프로토콜을 보고 인쇄하실 수 있습니다. 오피스에서 안내받은 코드가 필요합니다.'),
        ('Therapists, click here &rarr;', '치료사 전용 페이지 (영어) &rarr;'),
        ('<h3>Find a certified hand therapist near you</h3>', '<h3>가까운 공인 수부 재활치료사 찾기</h3>'),
        ('The Hand Therapy Certification Commission keeps a directory of certified hand therapists (CHTs). Enter your zip code and choose a mile range to see therapists close to home or work.',
         'Hand Therapy Certification Commission에서 공인 수부 재활치료사(CHT) 명단을 관리합니다. 우편번호(zip code)를 입력하고 거리(마일)를 고르면 집이나 직장 근처의 치료사를 찾을 수 있습니다.'),
        ('</b>Enter your zip code</li>', '</b>우편번호 입력</li>'),
        ('</b>Choose a mile range</li>', '</b>거리 선택</li>'),
        ('</b>Confirm your insurance</li>', '</b>보험 확인</li>'),
        ('Find a CHT at htcc.org &rarr;', 'htcc.org에서 CHT 찾기 (영어) &rarr;'),
        ('<strong>Check your insurance first:</strong> not every therapist accepts every insurance plan. Before your first visit, call your insurance company and the therapy office to confirm the therapist is in your network and that hand therapy is covered.',
         '<strong>먼저 보험을 확인하세요:</strong> 치료사마다 받는 보험이 다릅니다. 첫 방문 전에 보험사와 치료실에 전화해서 치료사가 내 보험 네트워크에 포함되는지, 수부 재활치료가 보험으로 보장되는지 확인하세요.'),
        ('<h3>Occupational/Hand therapists in Manhattan and Brooklyn</h3>', '<h3>맨해튼과 브루클린의 작업치료사/수부 재활치료사</h3>'),
        ('These therapists treat hand patients near our offices. You are free to choose any therapist. Call the clinic to schedule, and bring your therapy prescription and insurance card.', '저희 오피스 근처에서 손 환자를 치료하는 치료사입니다. 원하시는 다른 치료사에게 가셔도 됩니다. 치료실에 전화해서 예약하시고, 재활 처방전과 보험 카드를 가져가세요.'),
        ('<h4 class="ht-boro">Manhattan</h4>', '<h4 class="ht-boro">맨해튼</h4>'),
        ('<h4 class="ht-boro">Brooklyn</h4>', '<h4 class="ht-boro">브루클린</h4>'),
        ('<p class="ht-sub"><b>Subway</b>', '<p class="ht-sub"><b>지하철</b>'),
        ('(between 67th and 68th St)', '(67th St와 68th St 사이)'),
        ('(between Broadway and 8th Ave)', '(Broadway와 8th Ave 사이)'),
        ('(inside Equinox)', '(Equinox 안)'),
        ('(entrance on Atlantic Ave)', '(입구는 Atlantic Ave 쪽)'),
        ('(between 6th and 7th Ave)', '(6th Ave와 7th Ave 사이)'),
        ('(near Pratt Institute)', '(Pratt Institute 근처)'),
        ('Schedules can change, so confirm the therapist and location when you call.', '근무 일정은 바뀔 수 있으니 전화하실 때 치료사와 지점을 확인하세요.'),
        ('<b>03</b> / Preparing for Surgery', '<b>03</b> / 수술 준비'),
        ('<h2>Frequently Asked Questions</h2>', '<h2>자주 묻는 질문</h2>'),
        ('General answers. Your care team will give you instructions specific to your procedure.', '일반적인 답변입니다. 받으실 수술에 대한 자세한 안내는 의료진이 따로 드립니다.'),
        ('<summary>Will I be asleep for hand surgery?</summary><p>Most hand surgery is done with a regional nerve block or local anesthesia, often with light sedation. You will be comfortable and usually go home the same day. Your anesthesiologist will review the options with you on the day of surgery.</p>',
         '<summary>손 수술은 전신 마취로 하나요?</summary><p>손 수술은 대부분 팔만 마취하는 신경 차단 마취나 국소 마취로 하며, 가벼운 진정제를 함께 쓰는 경우가 많습니다. 편안하게 수술받으시고 대개 당일 귀가합니다. 어떤 마취를 할지는 수술 당일 마취과 의사와 함께 정합니다.</p>'),
        ('<summary>Do I need medical clearance before surgery?</summary><p>Depending on your age and health history, you may need a visit with your primary care physician and some testing before surgery. Our office will tell you what is needed when your surgery is scheduled.</p>',
         '<summary>수술 전에 검진이 필요한가요?</summary><p>나이와 병력에 따라 수술 전에 주치의 진료와 몇 가지 검사가 필요할 수 있습니다. 수술 일정이 잡히면 무엇이 필요한지 오피스에서 알려 드립니다.</p>'),
        ('<summary>Should I stop my medications?</summary><p>Do not stop any medication, including blood thinners, without instructions. Our team will tell you which medications to hold and for how long.</p>',
         '<summary>먹던 약을 끊어야 하나요?</summary><p>혈액 희석제를 포함해 어떤 약이든 안내받기 전에는 끊지 마세요. 어떤 약을 얼마 동안 끊어야 하는지 의료진이 알려 드립니다.</p>'),
        ('<summary>When can I go back to work?</summary><p>It depends on the procedure and your job. Many desk workers return within days of a carpal tunnel or trigger finger release. Jobs that require heavy lifting may need several weeks. We will give you a work note.</p>',
         '<summary>언제 다시 일할 수 있나요?</summary><p>수술과 하시는 일에 따라 다릅니다. 사무직은 손목터널 증후군 수술이나 방아쇠 수지 수술 후 며칠 안에 복귀하는 경우가 많습니다. 무거운 물건을 드는 일을 하시면 몇 주가 걸릴 수 있습니다. 직장에 제출할 소견서를 써 드립니다.</p>'),
        ('<summary>When can I drive?</summary><p>You should not drive while wearing a splint or cast, while taking narcotic pain medicine, or until you can safely grip the steering wheel.</p>',
         '<summary>언제 운전할 수 있나요?</summary><p>부목이나 깁스를 하고 있거나 마약성 진통제를 드시는 동안에는 운전하지 마세요. 운전대를 안전하게 잡을 수 있게 된 뒤에 운전하셔야 합니다.</p>'),
        ('<summary>When should I call the office?</summary><p>Call (718) 208-1440 for fever, spreading redness, drainage from the incision, pain that is not controlled by medication, or numbness that is worsening. For emergencies, call 911.</p>',
         '<summary>언제 오피스에 전화해야 하나요?</summary><p>열이 나거나, 붉은 기가 번지거나, 수술 부위에서 진물이 나거나, 약을 먹어도 통증이 가라앉지 않거나, 저림이 점점 심해지면 (718) 208-1440으로 전화하세요. 응급 상황에는 911로 전화하세요.</p>'),
    ],
}

KO_SECTIONS = ("fracture-care", "patient-resources/")


def swap(s, pairs, name, required=True):
    for en, ko in pairs:
        if en not in s:
            if required:
                raise SystemExit(f"build_main_ko: {name}.html no longer has this English text; update _src/build_main_ko.py:\n  {en[:120]}")
            continue
        s = s.replace(en, ko)
    return s


def ko_link(m):
    """Point a relative link at the Korean page when one exists; leave it in English otherwise."""
    attr, path, frag = m.group(1), m.group(2), m.group(3) or ""
    if path in ("index.html", "about.html", "conditions.html", "contact.html", "patients.html"):
        return f'{attr}="{path[:-5]}-ko.html{frag}"'
    if path.endswith("/") and path.startswith(KO_SECTIONS) and os.path.exists(os.path.join(ROOT, path, "index-ko.html")):
        return f'{attr}="{path}index-ko.html{frag}"'
    return m.group(0)



KO_NUM = {"1": "한", "2": "두", "3": "세", "4": "네", "5": "다섯"}


def subway_ko(span):
    """Korean hospital style for a subway line: '역 (A·B 노선), 도보 한 블록 거리'."""
    lines = lambda x: "·".join(p.strip() for p in x.split(",")) + " 노선"
    span = re.sub(r"([^<>]+?) \(([^)]+)\), (\d) blocks?",
                  lambda m: f"{m.group(1)}역 ({lines(m.group(2))}), 도보 {KO_NUM[m.group(3)]} 블록 거리", span)
    span = re.sub(r"([^<>]+?) \(([^)]+)\), closest",
                  lambda m: f"{m.group(1)}역 ({lines(m.group(2))}), 가장 가까운 역", span)
    span = re.sub(r"([^<>]+?) \(([^)]+)\) and ([^<>]+?) \(([^)]+)\), nearby",
                  lambda m: f"{m.group(1)}역 ({lines(m.group(2))}), {m.group(3)}역 ({lines(m.group(4))})도 가까움", span)
    return span


def build():
    n_cond = len(glob.glob(os.path.join(ROOT, "_src", "ko", "conditions", "*.txt")))
    n_rec = len(glob.glob(os.path.join(ROOT, "_src", "ko", "recovery", "*.txt")))
    written = []
    for name in PAGES:
        s = open(os.path.join(ROOT, name + ".html"), encoding="utf-8").read()
        title, desc = HEAD[name]
        url = f"{BASE}/{name}-ko.html"
        s = s.replace('<html lang="en">', '<html lang="ko">', 1)
        s = re.sub(r"<title>.*?</title>", f"<title>{title}</title>", s, count=1)
        s = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + desc, s, count=1)
        s = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + title, s, count=1)
        s = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + desc, s, count=1)
        s = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">', s, count=1)
        s = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{url}">', s, count=1)
        s = s.replace("family=Inter:wght@400;500;600&", "family=Inter:wght@400;500;600&family=Noto+Sans+KR:wght@400;500;600&family=Noto+Serif+KR:wght@500;600&", 1)
        if name == "patients":
            s = swap(s, [('<span class="num">15 guides</span>', f'<span class="num">안내 {n_cond}개</span>'),
                         ('<span class="num">16 guides</span>', f'<span class="num">안내 {n_rec}개</span>')], name)
        if name == "conditions":
            s = re.sub(r'<a class="cond-link es" href="([^"]+)/index-es\.html" lang="es">Español</a>',
                       r'<a class="cond-link es" href="\1/index.html" lang="en">English</a>', s)
        s = swap(s, PAGE[name], name)
        s = swap(s, LOCATIONS, name, required=False)
        s = swap(s, SHARED, name)
        s = re.sub(r'title="Map of ([^"]+)"', r'title="\1 지도"', s)
        s = re.sub(r'(<span class="subway">.*?</span>)', lambda m: subway_ko(m.group(1)), s, flags=re.S)
        s = re.sub(r'(href)="([^"#:?]+\.html|[^"#:?]+/)(#[^"]*)?"', ko_link, s)
        en_href = "./" if name == "index" else f"{name}.html"
        s, k = re.subn(r'<div class="lang-pick">.*?</div>', lambda m: lang_pick(en_href, f"{name}-ko.html", "ko"), s, flags=re.S)
        if k != 1:
            raise SystemExit(f"build_main_ko: {name}.html needs exactly one language switch in the top bar")
        open(os.path.join(ROOT, name + "-ko.html"), "w", encoding="utf-8").write(s)
        written.append(f"/{name}-ko.html")
    return written


if __name__ == "__main__":
    print("built", ", ".join(build()))
