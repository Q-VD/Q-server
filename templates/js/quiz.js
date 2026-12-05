const question = [
    { q: "What does HTML stand for?", answers: ["HyperText Markup Language", "Hot Tamale Mild Lemonade", "How To make lasagna"], correct: 0 },  // Question 1
    { q: "What is the capital of Italy?", answers: ["Rome", "Milan", "Venice"], correct: 0 },                                                   // Question 2 
    { q: "Which planet has the most moons?", answers: ["Earth", "Saturn", "Mars"], correct: 1 },                                                // Question 3  
    { q: "How does a sailboat move?", answers: ["By the wind", "By the water", "By the sail"], correct: 0 },                                    // Question 4
    { q: "What is the capital of France?", answers: ["London", "Berlin", "Paris"], correct: 2 },                                                // Question 5
    { q: "What is the largest planet in our solar system?", answers: ["Earth", "Jupiter", "Saturn"], correct: 1 },                              // Question 6
    { q: "What is the boiling point of water?", answers: ["100°C", "0°C", "50°C"], correct: 0 },                                                // Question 7
    { q: "Which country is known for the Great Wall?", answers: ["China", "India", "Japan"], correct: 0 },                                      // Question 8
    { q: "What is the largest ocean on Earth?", answers: ["Atlantic Ocean", "Indian Ocean", "Pacific Ocean"], correct: 2 },                     // Question 9
    { q: "What is the chemical symbol for gold?", answers: ["Au", "Ag", "Fe"], correct: 0 },                                                    // Question 10
    { q: "Which programming language is known for its snake logo?", answers: ["Python", "Java", "C++"], correct: 0 },                           // Question 11
    { q: "What is the smallest prime number?", answers: ["1", "2", "3"], correct: 1 },                                                          // Question 12
    { q: "Which country is known as the Land of the Rising Sun?", answers: ["China", "Japan", "Thailand"], correct: 1 },                        // Question 13
    { q: "What is the main ingredient in guacamole?", answers: ["Tomato", "Avocado", "Onion"], correct: 1 },                                    // Question 14
    { q: "What is the speed of light?", answers: ["299,792 km/s", "150,000 km/s", "1,000,000 km/s"], correct: 0 },                              // Question 15
    { q: "Which element has the atomic number 1?", answers: ["Oxygen", "Hydrogen", "Carbon"], correct: 1 },                                     // Question 16
    { q: "What is the largest mammal in the world?", answers: ["Elephant", "Blue Whale", "Giraffe"], correct: 1 },                              // Question 17
    { q: "Which planet is known as the Red Planet?", answers: ["Mars", "Venus", "Jupiter"], correct: 0 },                                       // Question 18
    { q: "What is the currency of Japan?", answers: ["Yen", "Dollar", "Euro"], correct: 0 },                                                    // Question 19
    { q: "What is the chemical symbol for gold?", answers: ["Au", "Ag", "Fe"], correct: 0 },                                                    // Question 20
    { q: "Which programming language is known for its snake logo?", answers: ["Python", "Java", "C++"], correct: 0 },                           // Question 21
    { q: "What is the smallest prime number?", answers: ["1", "2", "3"], correct: 1 },                                                          // Question 22
    { q: "Which country is known as the Land of the Rising Sun?", answers: ["China", "Japan", "Thailand"], correct: 1 },                        // Question 23
    { q: "What is the main ingredient in guacamole?", answers: ["Tomato", "Avocado", "Onion"], correct: 1 },                                    // Question 24
    { q: "What is the speed of light?", answers: ["299,792 km/s", "150,000 km/s", "1,000,000 km/s"], correct: 0 },                              // Question 25
    { q: "Which element has the atomic number 1?", answers: ["Oxygen", "Hydrogen", "Carbon"], correct: 1 },                                     // Question 26
    { q: "How many continents are there on Earth?", answers: ["5", "6", "7"], correct: 2 },                                                     // Question 27
    { q: "Which planet is known as the Red Planet?", answers: ["Mars", "Venus", "Jupiter"], correct: 0 },                                       // Question 28
    { q: "What is the currency of Japan?", answers: ["Yen", "Dollar", "Euro"], correct: 0 },                                                    // Question 29
    { q: "What is the tallest mountain in the world?", answers: ["Mount Everest", "K2", "Kangchenjunga"], correct: 0 },                         // Question 30
    { q: "Which gas do plants absorb from the atmosphere?", answers: ["Oxygen", "Carbon Dioxide", "Nitrogen"], correct: 1 },                    // Question 31
    { q: "What is the largest desert in the world?", answers: ["Sahara Desert", "Gobi Desert", "Antarctic Desert"], correct: 2 },               // Question 32
    { q: "Which organ is responsible for pumping blood throughout the body?", answers: ["Lungs", "Heart", "Kidneys"], correct: 1 },             // Question 33
    { q: "Which organ is responsible for pumping blood throughout the body?", answers: ["Lungs", "Heart", "Kidneys"], correct: 1 },             // Question 34
    { q: "What is the chemical formula for table salt?", answers: ["NaCl", "H2O", "C6H12O6"], correct: 0 },                                     // Question 35
    { q: "What is the chemical formula for water?", answers: ["H2O", "CO2", "NaCl"], correct: 0 },                                              // Question 36
    { q: "What is the main language spoken in Brazil?", answers: ["Spanish", "Portuguese", "French"], correct: 1 },                             // Question 37
    { q: "Which planet is known for its rings?", answers: ["Saturn", "Jupiter", "Uranus"], correct: 0 },                                        // Question 38
    { q: "What is the largest continent on Earth?", answers: ["Africa", "Asia", "Europe"], correct: 1 },                                        // Question 39
    { q: "What is the chemical symbol for silver?", answers: ["Ag", "Au", "Si"], correct: 0 },                                                  // Question 40
    { q: "What is the most used tool in dayliy life?", answers: ["Smartphone", "Laptop", "Television"], correct: 0 },                           // Question 41
]; 
let current = 0;
let score = 0;

function show(){
    const { q, answers } = question[current];

    document.getElementById("question").textContent = q;

    document.getElementById("question-number").textContent = current + 1;

    const box = document.getElementById("answer");
    box.replaceChildren();

    answers.forEach((text, i) => {
        const button = document.createElement("button");
        button.textContent = text;
        button.onclick = () => pick(i);
        box.append(button);
    });
}

function pick(i) {
    if (i === question[current].correct) score ++;
    current++;
    if(current < question.length) show();
    else document.getElementById("score").textContent = `You got ${score} out of ${question.length}!`
}

show();