# Arnold Law — facts (every line sourced in notes.md)
NAME='Arnold Law'
STREET='718 N Orange Ave'; CITY='Green Cove Springs'; REGION='FL'; ZIP='32043'
ADDR=f'{STREET}, {CITY}, {REGION} {ZIP}'
PHONE='(904) 284-5618'; TEL='tel:+19042845618'
PHONE2='(904) 264-3627'; TEL2='tel:+19042643627'
FAX='(904) 284-5937'; EMAIL='arnoldlawyers@gmail.com'
LAT,LNG=30.001887,-81.684437
GMAPS='https://www.google.com/maps/place/Arnold+Law/@30.001887,-81.684437,17z/data=!4m6!3m5!1s0x88e5d0a5c7a7cd1d:0x573f52f41b65a769!8m2!3d30.001887!4d-81.684437!16s%2Fg%2F1tpn3cwb'
DIRS='https://www.google.com/maps/dir/?api=1&destination=Arnold+Law,+718+N+Orange+Ave,+Green+Cove+Springs,+FL+32043'
OLDSITE='https://www.arnoldlawyers.com/'
RATING=4.5; COUNT=132
HOURS_TXT='Mon–Fri 8:30 AM – 5:30 PM'
SLOGAN='Weathering legal storms since 1973'
COUNTIES=['Clay','Duval','St. Johns']
# photos: key -> (file, alt)
PH={
 'court':('courtroom-jim-jimmy-arnold','Jim Arnold and Jimmy Arnold standing in the aisle of a historic wood-paneled courtroom'),
 'chouse':('attorneys-clay-county-courthouse','Jim and Jimmy Arnold outside the Clay County courthouse in Green Cove Springs'),
 'shake':('jimmy-and-jim-arnold-handshake','Jimmy Arnold and Jim Arnold shaking hands'),
 'lectern':('attorneys-reviewing-at-lectern','Jimmy and Jim Arnold reviewing papers together at a courtroom lectern'),
 'library':('attorneys-law-library','Jimmy and Jim Arnold in front of shelves of law books'),
 'jimsign':('jim-arnold-office-sign','Jim Arnold in front of the Law Offices L.J. Arnold III sign'),
 'jim':('jim-arnold-portrait','Portrait of attorney Jim Arnold (L.J. Arnold III)'),
 'jimmy':('jimmy-arnold-portrait','Portrait of attorney Jimmy Arnold (L.J. Arnold IV) in front of law books'),
 'jimmybw':('jimmy-arnold-black-white','Black and white portrait of attorney Jimmy Arnold'),
 'doors':('fourth-judicial-circuit-doors','Courtroom doors etched with the seal of the Fourth Judicial Circuit of Florida'),
 'conf':('conference-room-law-library','Arnold Law conference room with a wall of law books'),
 'wait':('arnold-law-waiting-room','The Arnold Law waiting room'),
 'portico':('office-portico-entrance','The Arnold Law office entrance under its red tile portico'),
 'door':('law-offices-lj-arnold-iii-door','Law Offices L.J. Arnold III sign beside the office door'),
 'street':('office-from-orange-ave','The Arnold Law office building seen from North Orange Avenue'),
 'tower':('clay-county-courthouse-clock-tower','The historic Clay County courthouse clock tower in Green Cove Springs'),
 'flags':('courthouse-flags','American and Florida flags outside the Clay County courthouse'),
 'hist':('historic-group-photo','A framed black and white group photograph that hangs in the office'),
 'jimhist':('jim-arnold-historic-photo','Jim Arnold pointing to the framed historic group photograph in the office'),
 'seal':('florida-seal-glass','The Great Seal of the State of Florida etched in glass'),
 'bobble':('jimmy-arnold-bobblehead','A Jimmy Arnold bobblehead standing among law books'),
}
ATT={
 'jim':{'name':'Jim Arnold','legal':'L.J. Arnold III','bar':'154474','admitted':'1973','school':'University of Florida College of Law (1972)','role':'Founder · Managing Partner',
   'areas':['Family law','Real estate law','Estate planning'],
   'facts':[('Admitted to The Florida Bar','May 1, 1973','Florida Bar directory'),('Law school','University of Florida, 1972','Florida Bar directory'),('Also studied at','The Citadel','From their site'),('Founded','Arnold Law, 1973','From their site'),('Community','Founding member, Clay County Bar Association','From their site'),('Public service','Has served as Green Cove Springs City Attorney','From their site')],
   'bio':'Jim started Arnold Law in 1973, the same year he was admitted to The Florida Bar. He is a founding member of the Clay County Bar Association, has served as Green Cove Springs City Attorney, and brings common sense to his legal counsel.'},
 'jimmy':{'name':'Jimmy Arnold','legal':'L.J. Arnold IV','bar':'76825','admitted':'2010','school':'Florida Coastal School of Law (2009)','role':'Partner',
   'areas':['Criminal defense','DUI','Probate'],
   'facts':[('Admitted to The Florida Bar','April 16, 2010','Florida Bar directory'),('Law school','Florida Coastal School of Law, 2009','Florida Bar directory'),('Firm position','Partner','Florida Bar directory')],
   'bio':'Jimmy is the second generation at Arnold Law. He handles the firm\'s criminal defense, DUI and probate matters, and provides free consultations in person or over the phone for people charged with, or under investigation for, criminal offenses.'},
}
# docket selector + practice page. Lists are the matters named on arnoldlawyers.com
PRACTICE=[
 {'id':'criminal','tab':'Criminal defense','caption':'State of Florida v. You','who':'jimmy','photo':'doors',
  'lead':'Arrested or under investigation in Clay, Duval or St. Johns County? Jimmy Arnold handles the firm\'s criminal defense work, from first appearance onward.',
  'items':['Assault & battery','Burglary & theft','Domestic violence','Drug offenses & trafficking','Drug paraphernalia','Expungement','Hit and run','Juvenile offenses','Probation violation','Sex crimes','Suspended license','Traffic infractions','Violating a restraining order','Weapons offenses','Manslaughter & murder defense'],
  'q':'What rights do I have after an arrest?','a':'You are entitled to rights guaranteed under the constitution of the United States and the bill of rights. The arresting officer may go over your rights in the Miranda warning. These rights include the right to an attorney, right to remain silent and right to a trial by jury.'},
 {'id':'dui','tab':'DUI / BUI','caption':'In re: A DUI or BUI arrest','who':'jimmy','photo':'flags',
  'lead':'DUI and boating-under-the-influence charges move on tight deadlines. The firm handles DUI and BUI defense, Florida drunk-driving charges and suspended licenses.',
  'items':['DUI','BUI (boating under the influence)','Florida drunk driving laws','Suspended license','Traffic infractions','Payment plans'],
  'q':'How much are your fees?','a':'Criminal law fees are generally done on a flat fee basis. The amount of the fee depends on the level of felony or misdemeanor you are accused of committing and the complexity of the case. All fees are reasonable and payment plans may be accepted.'},
 {'id':'family','tab':'Family law','caption':'In re: The marriage or family of You','who':'jim','photo':'shake',
  'lead':'Divorce, custody and support matters, contested or not. Jim Arnold handles the firm\'s family law work.',
  'items':['Divorce, contested & uncontested','Alimony','Child custody & timesharing','Child support','Modifications of orders','Paternity','Adoption','Name change','Prenuptial agreements','Relocation','Separation','Mediation','Gray divorce','Domestic violence injunctions'],
  'q':'How long will it take to get divorced?','a':'The length of time depends on whether the case is contested or uncontested and the complexity of the case. Usually 3 to 6 months depending on the courts calendar.'},
 {'id':'estate','tab':'Probate & estates','caption':'In re: The estate of a loved one','who':'both','photo':'library',
  'lead':'Wills, trusts and probate. Jim Arnold handles estate planning and Jimmy Arnold handles probate.',
  'items':['Last will and testament','Living trust','Irrevocable trust','Living will','Power of attorney','Lady bird deed','Land trust','Special needs trust','Gun trust','Medicaid planning','Elder law & guardianship','Probate','Trust administration','Digital assets & cryptocurrency'],
  'q':'Do I need a will?','a':'No you do not need a will. However, it is highly advisable that everyone have a last will and testament because Florida law changes from time to time and you would not want the Florida Legislature determining how your estate assets are divided upon your loved ones.'},
 {'id':'realestate','tab':'Real estate','caption':'In re: The property at your address','who':'jim','photo':'portico',
  'lead':'Closings, title and real estate disputes. Jim Arnold handles the firm\'s real estate law, backed by a real estate department for closings.',
  'items':['Home purchases','Title & closings','Title insurance','Mail-away closings','Foreclosure defense','Evictions','Real estate disputes'],
  'q':'Do I need to attend the closing?','a':'Normally if you live in the vicinity you would want to attend the closing although, it is not mandatory. We also do mail away closing on a routine basis and we can handle the closing for you by simply having you pre-sign the documents.'},
]
ALSO=['Personal injury','Slip and fall accidents','Medical malpractice','Workers\' compensation']
# Reviews: verbatim, stars not recorded -> "Google review" label. Non-results-oriented picks only.
REVIEWS=[
 ('Amanda O.','about a year ago','I can’t say enough good things about Jimmy Arnold IV and his team. They helped me through one of the most stressful times of my life with professionalism, compassion, and honesty. They always kept me informed, explained everything clearly, …'),
 ('Farzana Y.','3 weeks ago','I had a great experience working with Attorney Jimmy Arnold throughout my FWC case. He was extremely helpful, professional, and supportive every step of the way. He took the time to guide me through the process, answer my questions, and …'),
 ('Kevin R.','11 months ago','I had not only one but two "free" phone consults with Jimmy Arnold IV at Arnold Law in Green Cove Springs, Florida. Jimmy was very cordial and understanding to my unique situation and gave me great advice and options that I\'m still mulling …'),
 ('Ximena C.','3 weeks ago','Mr Arnold is really good in what he do ,he take care of our case and everything was ok, if u are looking for a good lawer I recomend him 100%'),
]
SNIPPETS=['Both Jim and his staff were very professional and handled my situation quickly.','10/10 service that Jimmy dude is a real one super honest and helpful.']
SITE_T=[('Patrick Fields, CPA','Duval Fields CPA Group, PA','The Arnold\'s are honest, reliable, and experienced. They have a great reputation and can back it.'),
        ('Dan Pasky, JD','Mc Glinchey Stafford PLLC','I highly recommend Arnold Law. Friendly and capable attorneys.'),
        ('Dr. Geoffrey L. Risley Sr., MD','Cardiothoracic & Vascular Surgical','Friendly, knowledgeable & expeditious. Five Stars.'),
        ('James D.','','Great criminal defense attorneys who knows the law inside and out. I highly recommend Arnold Law when it comes to criminal matters.'),
        ('Max Moody','President, Max Fire Protection, LLC','I am a local business owner in Jacksonville area and Arnold Law has played a critical part in developing the contractual structure for my business. Because of Arnold Law, I feel confident moving forward knowing that all areas of my business are protected. Furthermore, Arnold Law has been a huge help with the estate of my grandfather. With hard work and dedication, we settled the case with very few headaches. I was very pleased with time frame it was completed in and was always kept abreast of what was transpiring. I really appreciate you helping me to grow my business as well as taking care of my personal matters. Thank you!')]
FAQ={
 'Criminal defense':[
  ('What rights do I have after an arrest?',PRACTICE[0]['a']),
  ('What can I do if I\'m arrested?','If you are arrested in Florida, you have rights. Remember, you have the right to remain silent. Written and oral statements can be used against you as evidence in court. You may ask to see a criminal attorney immediately. Proper representation can make all the difference in your case.'),
  ('How much are your fees?',PRACTICE[1]['a']),
  ('Can you keep me out of jail?','Your attorney is not the judge or the jury and cannot guarantee results but we will continue to work on your case until we have what we believe is the best possible result.'),
  ('How long will my case take?','In order to determine an estimate you must first have an initial consultation with an attorney. Every case is different and the range is from days to years depending on many factors.')],
 'Family law':[
  ('How do I start to get divorced?','Contact an attorney for an initial consultation. We can help you file a Petition for Dissolution of Marriage as well as other documents and pleadings to start the process.'),
  ('How long will it take to get divorced?',PRACTICE[2]['a']),
  ('How do I get full custody?','Florida courts favor shared parental responsibility unless it is in the best interest of the child to order otherwise.'),
  ('How much is this going to cost?','A retainer for attorney fees and costs will be required. An hourly rate will be applied to your retainer. The less complex the case the less expensive our retainer.'),
  ('Does Florida law have legal separation?','Yes, but there are several issues to resolve and either party may file for divorce at any time.')],
 'Real estate':[
  ('How do I set up a closing?','Contact an attorney for an initial consultation to help you set up a real estate closing, from contract to disbursement of funds. We have a real estate department to assist you with any of your real estate needs.'),
  ('Do I need to attend the closing?',PRACTICE[4]['a']),
  ('Do you handle real estate disputes?','Yes, our firm handles a multitude of real estate disputes and litigation including, but not limited to, mortgage foreclosures, partition lawsuits, contract disputes and many other types of real estate issues that may arise between a seller and a buyer.')],
 'Probate & estate planning':[
  ('What do I do when I have lost a loved one?','Contact one of our attorneys that handle probate matters so that we may properly advise the family. The first determination would be whether a last will and testament has been executed by the decedent. If there is no will, then Florida law generally determines who will inherit assets from the estate.'),
  ('Do I need a will?',PRACTICE[3]['a']),
  ('How do I avoid probate?','There are many ways in which to avoid probate. A few examples would include establishing a revocable living trust or disposing of assets prior to death. You may also setup many assets as a joint tenancy with the right of survivorship with a loved one to avoid probate and the expense associated therewith.'),
  ('Do I have to pay bills for a deceased spouse or parent?','No, unless you are personally responsible such as being a co-guarantor. After an estate is established by the court then the personal representative is obligated to pay debts provided there are sufficient assets in estate.')],
}
DISCLAIMER='The hiring of a lawyer is an important decision that should not be based solely upon advertisements. Before you decide, ask us to send you free written information about our qualifications and experience.'
NOT_ADVICE='This website is general information, not legal advice. Contacting Arnold Law through this site does not create an attorney-client relationship. Please don\'t send confidential information until an attorney has agreed to represent you.'
REVIEW_NOTE='Reviews reflect individual clients\' experiences. Every matter is different, and no attorney can guarantee an outcome. Prospective clients may not obtain the same or similar results.'
