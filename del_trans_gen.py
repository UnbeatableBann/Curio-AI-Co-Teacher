def photosynthesis_transcript_chunks():
    """
    Generator function that yields extended chunks of a fully realistic
    30-minute 7th-grade photosynthesis classroom transcript.
    Each call to next() returns the next chunk.
    """
    transcript_chunks = [
        # Chunk 1
        "Alright, settle down everyone… yes, even the back row. Good. So, today we’re talking about photosynthesis. "
        "Some of you might remember the word from last year, some of you might be hearing it for the first time — that’s okay. "
        "Let’s break it down. Photo means light, synthesis means to put together — so it’s basically ‘putting together with light.’ "
        "Plants use light to make their own food. They’re called autotrophs — they don’t eat other organisms like we do. "
        "Now, think about a plant left in a dark room for a few days… or maybe a week. What happens? Exactly, it droops, looks pale, maybe turns yellow. "
        "Light is essential. Write that down: Light is essential for photosynthesis. Plants also need carbon dioxide from the air and water from the soil. "
        "The roots absorb water, and it travels up through the stem to the leaves. Pretty fascinating, right? They’re like tiny plumbing systems inside the plant.",

        # Chunk 2
        "Inside the leaves, there are tiny structures called chloroplasts. Inside those are chlorophyll molecules — that’s the green pigment. "
        "Chlorophyll’s job is to capture sunlight. That’s why leaves are green. Sunlight energy is then used to combine carbon dioxide and water to make glucose — sugar — and oxygen. "
        "Oxygen is released through little openings called stomata. So every breath you take is connected to photosynthesis — incredible, isn’t it? "
        "Let’s repeat that to make sure it sticks: plants take in carbon dioxide and water, use sunlight to produce glucose, and release oxygen. "
        "Humans and animals rely on the oxygen. Glucose is used by the plant for energy, growth, or stored as starch.",

        # Chunk 3
        "Now, don’t worry about memorizing this formula yet, but here’s the chemical equation: six CO2 plus six H2O gives C6H12O6 plus six O2. "
        "Numbers balance the reaction. Think of a leaf as a solar-powered factory — sunlight in, sugar out. "
        "Let’s do a thought experiment. If we cover part of a leaf with black paper and leave it in sunlight, what do you think happens? Yes, correct — no glucose is produced in the covered part. "
        "We’ll test this in the lab soon using iodine — the area that produces starch turns blue-black. This proves sunlight is essential. "
        "The glucose made can be used immediately for energy, stored as starch, or turned into cellulose for building plant structures.",

        # Chunk 4
        "Photosynthesis only happens during the day, but respiration happens all the time. Plants ‘breathe’ in a sense — they constantly use some of their stored energy. "
        "Factors that affect the rate of photosynthesis include light intensity, carbon dioxide concentration, and temperature. "
        "If the light is dim, the plant slows down. Too hot or too cold, and the enzymes inside the plant cells don’t work properly. "
        "If CO2 is low, the plant can’t make much glucose. That’s why some greenhouses pump extra CO2 to boost plant growth. "
        "So, plants are like tiny factories — they need raw materials and energy to keep production running efficiently.",

        # Chunk 5
        "Let’s pause and think about the bigger picture. Forests, jungles, gardens — thousands of plants working together, producing oxygen and energy-rich food. "
        "Animals eat plants or other animals that ate plants. Humans eat plants or animals — we are part of the same chain. "
        "Photosynthesis is the engine of life — without it, there’s no food, no oxygen, no life. Repeat that in your head: engine of life. "
        "Glucose produced in plants is used for energy, converted to starch for storage, or used to make cellulose for growth. "
        "Even at night, plant cells continue respiration, using stored glucose for energy.",

        # Chunk 6
        "Now, a quick recap before we continue. Chloroplasts capture sunlight. Stomata allow gas exchange. Water moves up from roots, glucose moves through phloem. "
        "Factors: light, CO2, temperature. Cloudy day slows photosynthesis, too hot or too cold also slows it. Plants have evolved to optimize all of this. "
        "Some of you might be wondering about desert plants like cacti — good question. They store water, do photosynthesis more efficiently, sometimes at night to reduce water loss. "
        "Nature adapts. Isn’t that cool? Keep that in mind when you see different plants around you.",

        # Chunk 7
        "Alright, let’s do a few mental exercises. Imagine a day in the life of a leaf. Morning sunlight hits it, chlorophyll captures energy, CO2 enters, water absorbed, glucose produced. "
        "Oxygen released. Afternoon, more sunlight, more glucose. Evening comes, sun sets, photosynthesis stops. Nighttime, respiration continues. "
        "This cycle repeats every day, quietly powering the ecosystem. And all this without anyone noticing. Amazing, right? "
        "Remember, everything you eat, every breath you take — linked to this process.",

        # Chunk 8
        "Homework: draw a labeled diagram of photosynthesis, write the chemical equation, list three factors affecting the rate. Optional: observe a plant at home — one in sunlight, one in shade — note the differences. "
        "Next class we’ll discuss observations and do the starch test in the lab. Think about this over the weekend. Plants are quietly doing all this work, and we barely notice. "
        "Final recap — sunlight captured by chlorophyll, CO2 and water combine to make glucose, oxygen released, energy flows through ecosystems. Factors: light, CO2, temperature. "
        "Photosynthesis is essential for life. Keep that in mind."
    ]
    
    for chunk in transcript_chunks:
        yield chunk

# Example usage
transcript_generator = photosynthesis_transcript_chunks()