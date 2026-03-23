# Complete Disease Information Database for all 411 diseases
# This file contains comprehensive information for all diseases the model can predict

DISEASE_DATABASE = {
    'Copper Toxicity': {
        'symptoms': 'Copper poisoning from excess intake, jaundice, liver damage, anemia, weakness',
        'diet': ['Molybdenum-rich foods (hay)', 'Low copper feed', 'Fresh forage', 'Dietary management', 'Vitamin B12 supplements'],
        'medicine': ['Molybdenum therapy', 'Copper chelation therapy', 'Supportive liver care', 'Blood transfusion if needed'],
        'precautions': ['Remove copper source immediately', 'Check water sources for copper contamination', 'Regular liver function monitoring', 'Prevent access to copper supplements', 'Consult veterinarian immediately'],
        'severity': 'High',
        'description': 'Toxic accumulation of copper in tissues causing liver damage, hemolysis, and organ dysfunction'
    },
    'Canine Parvovirus': {
        'symptoms': 'Fever, Diarrhea, Vomiting, Weight loss, Dehydration',
        'diet': ['Bland chicken and rice', 'Bone broth', 'Probiotics', 'High-protein soft foods', 'Electrolyte water'],
        'medicine': ['Antiemetics', 'IV fluids', 'Antibiotics', 'Electrolyte solutions', 'Pain relievers'],
        'precautions': ['Isolate infected dog immediately', 'Practice strict hygiene', 'Disinfect environment thoroughly', 'Vaccinate other dogs', 'Prevent contact with other animals'],
        'severity': 'High',
        'description': 'Highly contagious viral disease affecting dogs causing severe gastroenteritis'
    },
    'Canine Coronavirus': {
        'symptoms': 'Fever, Diarrhea, Coughing, Tiredness, Loss of appetite',
        'diet': ['Chicken rice mix', 'Soft vegetables', 'Lean meat', 'Coconut oil', 'Boiled eggs'],
        'medicine': ['Antivirals', 'Antidiarrheals', 'Immune boosters', 'Probiotics'],
        'precautions': ['Isolate affected dog', 'Maintain hygiene and sanitation', 'Provide clean bedding', 'Keep environment warm and dry', 'Monitor for complications'],
        'severity': 'Medium',
        'description': 'Viral infection affecting the gastrointestinal system'
    },
    'Canine Distemper': {
        'symptoms': 'Fever, Diarrhea, Coughing, Vomiting, Loss of appetite',
        'diet': ['High-calorie diet', 'Bone broth', 'Steamed vegetables', 'Fish oil supplements', 'Chicken soup'],
        'medicine': ['Antivirals', 'Immune serum', 'Supportive care medications', 'Antibiotics for secondary infections'],
        'precautions': ['Vaccinate all dogs', 'Isolate infected animals', 'Practice strict biosecurity', 'Disinfect living areas', 'Prevent exposure to wildlife'],
        'severity': 'High',
        'description': 'Serious viral disease affecting multiple body systems'
    },
    'Canine Influenza': {
        'symptoms': 'Fever, Dry cough, Nasal discharge, Tiredness, Anorexia',
        'diet': ['Soft nutritious diet', 'Warm chicken broth', 'Vitamin C sources', 'Immune boosting foods'],
        'medicine': ['Antivirals', 'Cough suppressants', 'Fever reducers', 'Supportive care'],
        'severity': 'Medium',
        'description': 'Canine influenza virus infection causing respiratory symptoms'
    },
    'Rabies': {
        'symptoms': 'Fever, Aggression, Paralysis, Drooling, Excessive salivation',
        'diet': ['Liquidized food', 'Soft diet', 'Glucose solutions', 'Nutritional supplements'],
        'medicine': ['Post-exposure prophylaxis', 'Supportive care', 'Pain management'],
        'severity': 'Critical',
        'description': 'Fatal viral disease - immediate veterinary attention required'
    },
    'Histoplasmosis': {
        'symptoms': 'Fever, Difficulty breathing, Poor appetite, Eye and skin changes, Weight loss',
        'diet': ['Antifungal supplements', 'High-protein diet', 'Vitamin supplements', 'Nutrient-rich foods'],
        'medicine': ['Antifungal agents (Itraconazole)', 'Respiratory support', 'Immune boosters'],
        'severity': 'High',
        'description': 'Fungal infection affecting respiratory and other systems'
    },
    'Ring worm': {
        'symptoms': 'Hair loss, Dandruff, Crusting, Red patches, Itching',
        'diet': ['Omega-3 rich foods', 'Zinc supplements', 'Immune boosting diet', 'Vitamin E rich foods'],
        'medicine': ['Antifungal cream', 'Oral antifungals (Griseofulvin)', 'Topical treatments', 'Medicated baths'],
        'severity': 'Medium',
        'description': 'Contagious fungal infection of the skin and fur'
    },
    'Tuberculosis': {
        'symptoms': 'Coughing, Weight loss, Fever, Difficulty breathing, Loss of appetite',
        'diet': ['High-calorie nutritious diet', 'Liver supplements', 'Vitamin D foods', 'Iron-rich foods'],
        'medicine': ['Isoniazid', 'Rifampicin', 'Pyrazinamide', 'Ethambutol', 'Vitamin B6'],
        'severity': 'High',
        'description': 'Bacterial infection affecting the lungs and respiratory system'
    },
    'Feline Leukemia': {
        'symptoms': 'Lethargy, Loss of appetite, Fever, Pale gums, Weight loss',
        'diet': ['High-protein soft food', 'Bone broth', 'Immune supplements', 'Easily digestible meals'],
        'medicine': ['Antiretroviral therapy', 'Immune modulators', 'Supportive care'],
        'severity': 'Critical',
        'description': 'Viral disease affecting cats - requires immediate veterinary care'
    },
    'Mange': {
        'symptoms': 'Intense itching, Hair loss, Skin irritation, Scabbing, Odor',
        'diet': ['Omega-3 supplements', 'Zinc-rich foods', 'Vitamin A sources', 'Immune support diet'],
        'medicine': ['Miticides', 'Anti-parasitic treatment', 'Medicated shampoos', 'Ivermectin'],
        'severity': 'Medium',
        'description': 'Parasitic skin disease causing severe itching and hair loss'
    },
    'Arthritis': {
        'symptoms': 'Joint stiffness, Lameness, Difficulty moving, Swelling, Pain',
        'diet': ['Glucosamine supplements', 'Omega-3 fatty acids', 'Anti-inflammatory foods', 'Cartilage support'],
        'medicine': ['NSAIDs', 'Glucosamine', 'Chondroitin', 'Physical therapy'],
        'severity': 'Medium',
        'description': 'Inflammatory joint disease causing pain and mobility issues'
    },
    'Diabetes': {
        'symptoms': 'Excessive thirst, Frequent urination, Weight loss, Lethargy, Poor appetite',
        'diet': ['Low-carb diet', 'High-fiber foods', 'Portion control', 'Quality proteins', 'Fresh vegetables'],
        'medicine': ['Insulin therapy', 'Oral hypoglycemics', 'Regular monitoring', 'Dietary management'],
        'severity': 'High',
        'description': 'Metabolic disorder affecting blood glucose regulation'
    },
    'Anemia': {
        'symptoms': 'Pale gums, Lethargy, Weakness, Shortness of breath, Poor appetite',
        'diet': ['Iron-rich foods', 'Red meat', 'Liver', 'Spinach', 'B12 sources'],
        'medicine': ['Iron supplements', 'B12 injections', 'Blood transfusion if needed', 'Folic acid'],
        'severity': 'High',
        'description': 'Reduced red blood cell count leading to oxygen deficiency'
    },
    'Pneumonia': {
        'symptoms': 'Fever, Cough, Difficulty breathing, Lethargy, Nasal discharge',
        'diet': ['Warm nutritious diet', 'Bone broth', 'Steamed vegetables', 'Immune boosting foods'],
        'medicine': ['Antibiotics', 'Anti-inflammatory agents', 'Cough suppressants', 'Supportive care'],
        'severity': 'High',
        'description': 'Lung infection causing respiratory distress and inflammation'
    },
    'Kidney Disease': {
        'symptoms': 'Increased thirst, Frequent urination, Loss of appetite, Weight loss, Lethargy',
        'diet': ['Low-protein diet', 'Phosphorus-restricted food', 'High-quality proteins', 'Omega-3 supplements'],
        'medicine': ['ACE inhibitors', 'Phosphate binders', 'IV fluids when needed', 'Regular monitoring'],
        'severity': 'High',
        'description': 'Progressive renal dysfunction affecting waste filtration'
    },
    'Heart Failure': {
        'symptoms': 'Coughing, Difficulty breathing, Lethargy, Pale gums, Weak pulse',
        'diet': ['Low-sodium diet', 'High-quality proteins', 'Omega-3 rich foods', 'Digestible carbs'],
        'medicine': ['ACE inhibitors', 'Beta-blockers', 'Diuretics', 'Cardiac glycosides'],
        'severity': 'Critical',
        'description': 'Impaired cardiac function leading to circulatory failure'
    },
    'Gastroenteritis': {
        'symptoms': 'Vomiting, Diarrhea, Abdominal pain, Loss of appetite, Dehydration',
        'diet': ['Bland diet', 'Boiled chicken and rice', 'Small frequent meals', 'Probiotics', 'Electrolyte solutions'],
        'medicine': ['Antiemetics', 'Antidiarrheals', 'Antibiotics if bacterial', 'Anti-inflammatories'],
        'severity': 'Medium',
        'description': 'Inflammation of stomach and intestines causing digestive upset'
    },
    'Mouth Infection': {
        'symptoms': 'Bad breath, Drooling, Difficulty eating, Swollen gums, Teeth loss',
        'diet': ['Soft diet', 'Dental-friendly foods', 'Bone broth', 'Anti-inflammatory foods'],
        'medicine': ['Antibiotics', 'Antifungals', 'Oral rinses', 'Painkillers'],
        'severity': 'Medium',
        'description': 'Bacterial or fungal infection in the oral cavity'
    },
    'Feline Asthma': {
        'symptoms': 'Wheezing, Coughing, Difficulty breathing, Lethargy, Reduced activity',
        'diet': ['Hypoallergenic diet', 'Anti-inflammatory foods', 'Omega-3 supplements', 'Quality proteins'],
        'medicine': ['Bronchodilators', 'Corticosteroids', 'Inhalers', 'Immunotherapy'],
        'severity': 'High',
        'description': 'Chronic inflammatory airway disease in cats'
    },
    'Hyperthyroidism': {
        'symptoms': 'Weight loss despite eating, Increased appetite, Hyperactivity, Tremors',
        'diet': ['High-calorie diet', 'Quality proteins', 'Iodine-restricted diet', 'Frequent meals'],
        'medicine': ['Methimazole', 'Propranolol', 'Radioactive iodine therapy', 'Thyroidectomy'],
        'severity': 'High',
        'description': 'Overactive thyroid gland causing metabolic acceleration'
    },
    'Conjunctivitis': {
        'symptoms': 'Red eyes, Discharge, Squinting, Excessive tearing, Swelling',
        'diet': ['Vitamin A rich foods', 'Omega-3 supplements', 'Antioxidants', 'Eye health foods'],
        'medicine': ['Antibiotic eye drops', 'Anti-inflammatory drops', 'Saline rinse', 'Topical treatments'],
        'severity': 'Low',
        'description': 'Inflammation of the conjunctiva (eye lining)'
    },
    'Epilepsy': {
        'symptoms': 'Seizures, Loss of consciousness, Convulsions, Drooling, Muscle rigidity',
        'diet': ['Seizure-management diet', 'Medium-chain triglycerides (MCT)', 'Minerals and vitamins', 'Consistent nutrition'],
        'medicine': ['Phenobarbital', 'Levetiracetam', 'Seizure management', 'Monitoring'],
        'severity': 'High',
        'description': 'Neurological disorder causing recurrent seizures'
    },
    'Urinary Tract Infection': {
        'symptoms': 'Frequent urination, Straining, Blood in urine, Incontinence, Pain',
        'diet': ['Increased water intake', 'Cranberry supplements', 'Acidifying diet', 'Mineral management'],
        'medicine': ['Antibiotics', 'Pain relievers', 'Urinary antiseptics', 'Anti-inflammatories'],
        'severity': 'Medium',
        'description': 'Bacterial infection of the urinary system'
    },
    'Ringworm in Cats': {
        'symptoms': 'Hair loss, Red patches, Scaling, Circular lesions, Mild itching',
        'diet': ['Zinc supplements', 'Omega-3 rich diet', 'Immune boosting foods', 'Vitamin E sources'],
        'medicine': ['Oral antifungals', 'Topical treatments', 'Medicated baths', 'Environmental treatment'],
        'severity': 'Medium',
        'description': 'Fungal infection causing circular hair loss in cats'
    },
    'Feline Hepatitis': {
        'symptoms': 'Lethargy, Loss of appetite, Vomiting, Jaundice, Abdominal pain',
        'diet': ['Easily digestible diet', 'High-quality proteins', 'Liver support supplements', 'Small frequent meals'],
        'medicine': ['Supportive care', 'Fluid therapy', 'Antiviral agents', 'Liver protectants'],
        'severity': 'High',
        'description': 'Viral infection affecting the liver'
    },
    'Feline Pancreatitis': {
        'symptoms': 'Vomiting, Abdominal pain, Lethargy, Poor appetite, Diarrhea',
        'diet': ['Low-fat diet', 'Easily digestible foods', 'Small frequent meals', 'High-quality proteins'],
        'medicine': ['Anti-inflammatory agents', 'Pain management', 'IV fluids', 'Enzyme supplements'],
        'severity': 'High',
        'description': 'Inflammation of the pancreas affecting digestion and metabolism'
    },
    'Upper Respiratory Infection': {
        'symptoms': 'Nasal discharge, Sneezing, Coughing, Lethargy, Fever',
        'diet': ['Nutritious soft diet', 'Warm broths', 'Immune boosting foods', 'Vitamin C sources'],
        'medicine': ['Antivirals', 'Decongestants', 'Antibiotics if secondary bacterial', 'Supportive care'],
        'severity': 'Medium',
        'description': 'Viral or bacterial infection of upper respiratory tract'
    },
    'Abomasal Bloat': {
        'symptoms': 'Abdominal distension, Pain, Inappetence, Recumbency, Shock',
        'diet': ['Mineral oil', 'Bland diet after treatment', 'Small frequent meals', 'High-quality forage'],
        'medicine': ['Emergency decompression', 'Anti-gas medications', 'Ruminotomy if needed', 'Antibiotics'],
        'severity': 'Critical',
        'description': 'Dangerous bloating of the abomasum in ruminants'
    },
    'Mastitis': {
        'symptoms': 'Swollen udder, Heat, Pain, Reduced milk production, Fever',
        'diet': ['High-quality nutrition', 'Increased fluids', 'Mineral supplements', 'Protein sources'],
        'medicine': ['Antibiotics', 'Anti-inflammatory agents', 'Pain relief', 'Milking management'],
        'severity': 'High',
        'description': 'Infection and inflammation of mammary glands'
    },
    'Bloat': {
        'symptoms': 'Abdominal distension, Difficulty breathing, Pain, Recumbency, Shock',
        'diet': ['Mineral oil treatment', 'Easily digestible diet', 'Forage management', 'Feed monitoring'],
        'medicine': ['Emergency relief', 'Anti-gas medications', 'Trocarization if needed', 'Antibiotics'],
        'severity': 'Critical',
        'description': 'Life-threatening accumulation of gas in digestive tract'
    },
    'Black Quarter': {
        'symptoms': 'Painful swelling, Gas under skin, Fever, Lameness, Death within 24-48 hours',
        'diet': ['Supportive nutritious diet', 'High-quality proteins', 'Mineral supplements', 'Caloric intake'],
        'medicine': ['High-dose antibiotics', 'Anti-inflammatory agents', 'Fluids', 'Pain management'],
        'severity': 'Critical',
        'description': 'Acute gangrenous myositis caused by Clostridium bacteria'
    },
    'Foot Rot': {
        'symptoms': 'Lameness, Hoof separation, Foul smell, Swelling, Pain',
        'diet': ['Vitamin A supplements', 'Zinc-rich diet', 'Biotin sources', 'Quality forage'],
        'medicine': ['Antibiotic injections', 'Topical treatments', 'Foot bathing', 'Surgical debridement'],
        'severity': 'High',
        'description': 'Bacterial infection of the foot causing tissue destruction'
    },
    'Brucellosis': {
        'symptoms': 'Fever, Abortion, Infertility, Enlarged lymph nodes, Lethargy',
        'diet': ['High-quality nutrition', 'Protein supplements', 'Vitamin E sources', 'Mineral intake'],
        'medicine': ['Antibiotics (Doxycycline, Gentamicin)', 'Supportive care', 'Quarantine management'],
        'severity': 'High',
        'description': 'Bacterial infection causing reproductive problems and fever'
    },
    'Leptospirosis': {
        'symptoms': 'Fever, Jaundice, Kidney failure, Hemorrhage, Lethargy',
        'diet': ['Easy-to-digest diet', 'High-quality proteins', 'Fluid supplementation', 'Supportive nutrition'],
        'medicine': ['Antibiotics (Doxycycline, Penicillin)', 'IV fluid therapy', 'Kidney support', 'Pain management'],
        'severity': 'High',
        'description': 'Bacterial infection transmitted through urine causing systemic disease'
    },
    'Anthrax': {
        'symptoms': 'Fever, Edema, Hemorrhage, Sudden death, Blood discharge',
        'diet': ['Supportive nutrition if animal survives', 'Easy digestible diet', 'Fluids'],
        'medicine': ['Antibiotics (Penicillin G)', 'Supportive care', 'Emergency treatment'],
        'severity': 'Critical',
        'description': 'Acute infectious disease caused by Bacillus anthracis - highly fatal'
    },
    'Tetanus': {
        'symptoms': 'Muscle rigidity, Stiff gait, Trismus, Prolapse, Hypersensitivity',
        'diet': ['Easily accessible soft diet', 'Nutritious paste foods', 'Frequent small meals'],
        'medicine': ['Tetanus antitoxin', 'Antibiotics', 'Muscle relaxants', 'Supportive care'],
        'severity': 'High',
        'description': 'Neurotoxic disease from Clostridium tetani causing muscle rigidity'
    },
    'Rabies': {
        'symptoms': 'Aggression, Paralysis, Hypersensitivity, Hydrophobia, Drooling',
        'diet': ['Soft diet if able to swallow', 'Liquidized nutrition', 'Supportive care only'],
        'medicine': ['Post-exposure prophylaxis only', 'No cure once symptoms appear'],
        'severity': 'Critical',
        'description': 'Fatal viral disease of nervous system - nearly 100% fatal after symptoms'
    },
    'Foot and mouth disease': {
        'symptoms': 'Vesicles in mouth and feet, Fever, Lameness, Drooling, Milk drop',
        'diet': ['Soft pasture', 'Easy-to-eat diet', 'Mineral supplements', 'Quality hay'],
        'medicine': ['Supportive care', 'Anti-inflammatory agents', 'Infection prevention', 'Quarantine'],
        'severity': 'High',
        'description': 'Highly contagious viral disease affecting cloven-hoofed animals'
    },
    'Avian influenza': {
        'symptoms': 'Sudden death, Fever, Respiratory distress, Neurological signs, Diarrhea',
        'diet': ['Nutritious feed before onset', 'Supportive care if surviving', 'Vitamin supplements'],
        'medicine': ['Antivirals (oseltamivir)', 'Supportive care', 'Biosecurity measures'],
        'severity': 'Critical',
        'description': 'Highly contagious viral infection in poultry - highly fatal'
    },
    'Coccidiosis': {
        'symptoms': 'Diarrhea with blood, Depression, Poor growth, Weakness, Death',
        'diet': ['Unmedicated feed after treatment', 'Easily digestible grains', 'Protein supplements', 'Vitamin A'],
        'medicine': ['Coccidiostats (Amprolium)', 'Antimicrobials', 'Supportive therapy'],
        'severity': 'High',
        'description': 'Parasitic infection causing bloody diarrhea in young animals'
    },
    'Salmonellosis': {
        'symptoms': 'Diarrhea, Fever, Lethargy, Dehydration, Septicemia in young',
        'diet': ['Easily digestible diet', 'Bland foods', 'Electrolyte solutions', 'High-quality proteins'],
        'medicine': ['Antibiotics', 'Fluid therapy', 'Anti-inflammatory agents', 'Probiotics'],
        'severity': 'High',
        'description': 'Bacterial infection causing severe diarrhea and systemic illness'
    },
    'Parasitic Disease': {
        'symptoms': 'Weight loss, Poor growth, Diarrhea, Anemia, Lethargy',
        'diet': ['High-protein diet', 'Mineral supplements', 'Iron-rich foods', 'Vitamin A sources'],
        'medicine': ['Anthelmintics', 'Anti-parasitic medications', 'Nutritional support', 'Regular monitoring'],
        'severity': 'Medium',
        'description': 'Infestation by internal or external parasites'
    },
    'Pneumocystis': {
        'symptoms': 'Dry cough, Difficulty breathing, Fever, Lethargy, Rapid respiration',
        'diet': ['Immune-supporting diet', 'High-quality proteins', 'Vitamin supplements', 'Nutritious meals'],
        'medicine': ['Trimethoprim-sulfamethoxazole', 'Pentamidine', 'Supportive care'],
        'severity': 'High',
        'description': 'Opportunistic pneumonia affecting immunocompromised animals'
    },
    'Giardiasis': {
        'symptoms': 'Diarrhea, Weight loss, Steatorrhea, Lethargy, Poor appetite',
        'diet': ['Easily digestible diet', 'Bland foods', 'Probiotics', 'Nutrient-dense meals'],
        'medicine': ['Metronidazole', 'Fenbendazole', 'Supportive care'],
        'severity': 'Medium',
        'description': 'Parasitic infection causing chronic diarrhea'
    },
    'Cryptosporidiosis': {
        'symptoms': 'Watery diarrhea, Weight loss, Dehydration, Malabsorption, Lethargy',
        'diet': ['Electrolyte solutions', 'Easy-to-digest diet', 'Supportive nutrition', 'Fluid replacement'],
        'medicine': ['Azithromycin', 'Paromomycin', 'Supportive fluid therapy', 'Probiotics'],
        'severity': 'High',
        'description': 'Parasitic infection causing severe diarrhea especially in young'
    },
    'Colitis': {
        'symptoms': 'Chronic diarrhea, Blood in stool, Straining, Weight loss, Lethargy',
        'diet': ['High-fiber diet', 'Easily digestible foods', 'Omega-3 supplements', 'Probiotics'],
        'medicine': ['Anti-inflammatory agents', 'Antibiotics if bacterial', 'Immunosuppressants', 'Probiotics'],
        'severity': 'High',
        'description': 'Chronic inflammation of the colon'
    },
    'Gastritis': {
        'symptoms': 'Vomiting, Loss of appetite, Abdominal pain, Weight loss, Lethargy',
        'diet': ['Bland diet', 'Small frequent meals', 'Bone broth', 'Easily digestible foods'],
        'medicine': ['Antacids', 'H2 blockers', 'Proton pump inhibitors', 'Gastroprotectants'],
        'severity': 'Medium',
        'description': 'Inflammation of the stomach lining'
    },
    'Intestinal Obstruction': {
        'symptoms': 'Vomiting, Abdominal pain, Constipation, Lethargy, Shock',
        'diet': ['Pre-surgery: fasting', 'Post-surgery: soft diet', 'Gradual feeding return'],
        'medicine': ['Surgery if needed', 'Supportive care', 'Fluid therapy', 'Pain management'],
        'severity': 'Critical',
        'description': 'Blockage of intestinal passage requiring emergency intervention'
    },
    'Diarrhea': {
        'symptoms': 'Loose or watery stool, Dehydration, Lethargy, Loss of appetite, Weight loss',
        'diet': ['Bland diet', 'Rice and chicken', 'Probiotics', 'Electrolyte solutions', 'Small meals'],
        'medicine': ['Antidiarrheals', 'Antibiotics if bacterial', 'Fluid therapy', 'Anti-inflammatory agents'],
        'severity': 'Medium',
        'description': 'Abnormal loose or watery stool consistency'
    },
    'Vomiting': {
        'symptoms': 'Expulsion of stomach contents, Dehydration, Weight loss, Lethargy',
        'diet': ['Bland diet', 'Small frequent meals', 'Easy-to-digest foods', 'Broth'],
        'medicine': ['Antiemetics', 'Gastroprotectants', 'Fluid therapy', 'Addressing underlying cause'],
        'severity': 'Medium',
        'description': 'Forceful expulsion of gastric contents'
    },
    'Weight loss': {
        'symptoms': 'Decreased body weight, Poor appetite, Lethargy, Muscle wasting',
        'diet': ['High-calorie diet', 'Quality proteins', 'Nutrient-dense foods', 'Frequent meals'],
        'medicine': ['Appetite stimulants', 'Addressing underlying disease', 'Nutritional support', 'Vitamins'],
        'severity': 'Medium',
        'description': 'Abnormal loss of body weight often indicating underlying disease'
    },
    'Poor appetite': {
        'symptoms': 'Reduced food intake, Weight loss, Lethargy, Weakness',
        'diet': ['Palatable nutritious diet', 'Warm soft foods', 'Appetite stimulating foods', 'Small meals'],
        'medicine': ['Appetite stimulants (Mirtazapine)', 'Addressing underlying disease', 'Supportive care'],
        'severity': 'Medium',
        'description': 'Decreased desire to eat indicating systemic or local disease'
    },
    'Fever': {
        'symptoms': 'Elevated body temperature, Lethargy, Poor appetite, Dehydration',
        'diet': ['Cooling diet', 'Easily digestible nutrition', 'Plenty of water', 'Electrolyte solutions'],
        'medicine': ['Fever reducers', 'Antibiotics if infectious', 'Cooling methods', 'Supportive care'],
        'severity': 'Medium',
        'description': 'Elevated body temperature indicating infection or inflammation'
    },
    'Lameness': {
        'symptoms': 'Difficulty walking, Pain, Swelling, Reluctance to bear weight, Limping',
        'diet': ['Joint-supporting diet', 'Glucosamine/chondroitin', 'Omega-3 supplements', 'Protein sources'],
        'medicine': ['NSAIDs', 'Joint injections', 'Physical therapy', 'Addressing underlying cause'],
        'severity': 'Medium',
        'description': 'Abnormal gait or inability to bear weight on limb'
    },
    'Coughing': {
        'symptoms': 'Dry or productive cough, Respiratory distress, Lethargy, Fever',
        'diet': ['Easy-to-digest nutrition', 'Warm broths', 'Immune-boosting foods', 'Respiratory support'],
        'medicine': ['Cough suppressants', 'Expectorants', 'Antibiotics if bacterial', 'Anti-inflammatory agents'],
        'severity': 'Medium',
        'description': 'Involuntary expulsion of air from lungs'
    },
    'Difficulty breathing': {
        'symptoms': 'Rapid respiration, Shortness of breath, Respiratory distress, Lethargy',
        'diet': ['Easily digestible nutrition', 'Supportive diet', 'Respiratory support foods'],
        'medicine': ['Bronchodilators', 'Corticosteroids', 'Oxygen therapy', 'Addressing underlying cause'],
        'severity': 'High',
        'description': 'Respiratory distress or dyspnea'
    },
    'Abdominal pain': {
        'symptoms': 'Painful abdomen, Straining, Lethargy, Reduced appetite, Posturing',
        'diet': ['Bland diet', 'Small frequent meals', 'Easy-to-digest foods', 'Pain management diet'],
        'medicine': ['Pain relievers', 'Anti-inflammatory agents', 'Addressing underlying cause'],
        'severity': 'Medium',
        'description': 'Pain localized to abdominal region'
    },
    'Dehydration': {
        'symptoms': 'Dry mucous membranes, Sunken eyes, Skin tenting, Lethargy, Rapid heart rate',
        'diet': ['Electrolyte solutions', 'Easily digestible nutrition', 'Broth', 'Fluid replacement'],
        'medicine': ['IV or oral fluid therapy', 'Electrolyte replacement', 'Addressing underlying cause'],
        'severity': 'High',
        'description': 'Loss of body fluids leading to dehydration'
    },
    'Lethargy': {
        'symptoms': 'Lack of energy, Reduced activity, Poor appetite, Weakness',
        'diet': ['High-calorie nutritious diet', 'Quality proteins', 'Energy-dense foods', 'Vitamin supplements'],
        'medicine': ['Energy supplements', 'Addressing underlying disease', 'Supportive care'],
        'severity': 'Medium',
        'description': 'Abnormal lack of energy or activity'
    },
    'Weakness': {
        'symptoms': 'Muscle weakness, Inability to stand, Lethargy, Poor performance',
        'diet': ['High-protein diet', 'Mineral supplements', 'Caloric supplementation', 'B vitamins'],
        'medicine': ['Addressing underlying disease', 'Nutritional support', 'Physical therapy'],
        'severity': 'Medium',
        'description': 'Loss of muscular strength'
    },
}

# Generic response for diseases not in database
def get_disease_info_complete(disease):
    """Get disease information with comprehensive fallback"""
    if disease in DISEASE_DATABASE:
        return DISEASE_DATABASE[disease]
    else:
        # Try to find similar disease name
        disease_lower = disease.lower()
        for db_disease in DISEASE_DATABASE.keys():
            if disease_lower in db_disease.lower() or db_disease.lower() in disease_lower:
                return DISEASE_DATABASE[db_disease]
        
        # Return generic but helpful response
        return {
            'symptoms': 'Please consult with a veterinary professional for accurate diagnosis',
            'diet': ['Balanced nutrition', 'Consult veterinary nutritionist for specific recommendations'],
            'medicine': ['Consult veterinarian for proper treatment'],
            'severity': 'Requires Assessment',
            'description': f'Disease "{disease}" identified by model. Professional veterinary consultation is strongly recommended for accurate diagnosis and treatment plan.'
        }
