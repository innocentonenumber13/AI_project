# Week One — What Is Intelligence?

## MINDLAB: What Is Intelligence, and Can We Build It?

The first week of MINDLAB focuses on one of the fundamental questions in Artificial Intelligence: **What is intelligence?**

Defining intelligence is not straightforward. A system may produce convincing answers without understanding their meaning, perform extremely well in a specific task without being able to learn new skills, or demonstrate intelligent behavior through interaction with its environment.

During this week, our team explored different philosophical and scientific perspectives on intelligence, developed our own definition, evaluated eight examples, and investigated how intelligent behavior can be demonstrated and measured.

---

# 1. Individual Arguments

Each team member examined intelligence from a different perspective and developed an individual argument based on the assigned readings.

## 1.1 Pouya Zamani — Searle's Chinese Room Argument and Its Criticisms

In his 1980 paper *Minds, Brains, and Programs*, John Searle introduces the Chinese Room thought experiment to argue that executing a computer program does not necessarily mean that the computer understands anything. In this experiment, a person who does not know Chinese is placed inside a room and given a set of instructions written in English. By following these instructions, the person can produce correct responses to Chinese symbols without understanding their meaning. Searle argues that computers work in a similar way: they manipulate symbols according to formal rules, but this process alone does not produce genuine understanding. In other words, syntax does not necessarily imply semantics.

However, three major objections have been raised against Searle's argument. The first is the **Systems Reply**. According to this objection, Searle focuses only on the individual inside the room, ignoring the larger system consisting of the person, the instructions, and the information-processing mechanisms. Although the person does not understand Chinese, the entire system might understand it. As Churchland and Churchland argue in *Could a Machine Think?* (1990), the fact that individual components lack a particular ability does not mean that the whole system lacks it. Just as individual neurons do not understand language, the brain as a whole can understand it.

The second objection emphasizes the **importance of interaction with the environment (Robot Reply)**. Critics argue that the Chinese Room is disconnected from the real world and only processes symbols without relating them to actual objects or experiences. If the same system were placed inside a robot equipped with cameras, sensors, and the ability to interact with its surroundings, its symbols could become connected to real objects and events. Through perception and interaction, the system might develop meaningful associations. Therefore, symbol processing should not be considered separately from a system's interaction with the world.

The third objection is the **Connectionist Argument**. Churchland and Churchland argue that Searle's experiment is based on a relatively simple model of computation, in which symbols are manipulated according to explicit rules. The human brain, however, consists of a complex network of neurons that interact and process information in parallel. A neural network that reproduces some of these structural and functional properties might achieve genuine understanding. Therefore, the Chinese Room may not be sufficient to demonstrate that all forms of computational systems are incapable of understanding.

In response to these objections, Sam S. Rakover, in his 1999 paper *The Computer That Simulated John Searle in the Chinese Room*, attempts to strengthen Searle's argument. First, he considers a modified version of the original experiment in which Searle memorizes all the instructions and information and performs every calculation in his own mind. In this situation, it becomes difficult to distinguish Searle from the entire system, since he has internalized all its components.

Rakover then introduces a hypothetical computer called **Golem**, which simulates not only Searle's behavior in the Chinese Room but also his internal statement: "I do not understand the meaning of the symbols I am processing." He considers four possible situations: the computer understands neither English nor Chinese; understands Chinese but not English; understands English but not Chinese; or understands both languages. The third situation corresponds to Searle's original experiment: Searle understands English but does not understand Chinese. Rakover argues that if the computer genuinely understands Chinese through its program, it is difficult to explain why it does not also understand the simulated English statement that Searle understands. He considers this a problem for the claim that the computer achieves genuine understanding.

Rakover also addresses the Connectionist Argument through Searle's **Chinese Gym** thought experiment. Imagine a large gymnasium filled with thousands of people, each performing the function of an individual unit in a neural network. Together, they simulate the operation of an entire neural network, even though none of them understands Chinese. Churchland and Churchland might argue that, just as individual neurons do not understand language while the brain does, the entire gymnasium could understand Chinese. Rakover responds by extending the Golem idea: even if a computer simulates the entire gymnasium and its parallel processes, the complexity of the system alone does not establish genuine understanding. Thus, he argues that the Connectionist Argument does not necessarily overcome Searle's central objection.

In conclusion, Searle's argument remains convincing in one important respect: **producing correct responses and successfully executing a program are not, by themselves, sufficient evidence of genuine understanding.** Nevertheless, the Chinese Room is a thought experiment with limitations. It does not conclusively prove that no artificial system could ever understand, particularly when considering systems that interact with their environment or possess complex neural architectures. Furthermore, Rakover's responses rely on assumptions about the relationship between simulation and understanding that remain open to debate. Therefore, Searle's argument provides a strong reason to question whether computational behavior alone demonstrates understanding, without necessarily ruling out the possibility of genuine machine intelligence.

**References**

- Searle, J. R. (1980). *Minds, Brains, and Programs*.
- Rakover, S. S. (1999). *The Computer That Simulated John Searle in the Chinese Room*.
- Churchland, P. M., & Churchland, P. S. (1990). *Could a Machine Think?*
- Shah, R. *Searle: Locked Inside His Own Chinese Room*.

---

## 1.2 Farbod moayedzadehrad — Intelligence Through the Turing Test

Defining intelligence has been a fundamental challenge in philosophy and artificial intelligence. Although humans can generally recognize intelligent behavior, determining what intelligence actually means is considerably more difficult. One possible approach was proposed by Alan Turing in 1950, who suggested replacing the question "Can machines think?" with an experimental method known as the Imitation Game, now commonly associated with the Turing Test.

According to this approach, a machine can be considered intelligent if its behavior is sufficiently similar to that of a human that an evaluator cannot reliably distinguish between them through conversation. This definition focuses on observable behavior rather than the internal mechanisms responsible for producing it.

The main strength of this approach is that it provides a practical and relatively objective way to evaluate machine intelligence. Instead of attempting to determine whether a machine possesses consciousness, emotions, or genuine understanding, we examine its ability to communicate, reason, respond to unfamiliar questions, and maintain meaningful conversations. These abilities are important aspects of human intelligence, and evaluating them through an experiment makes the concept less dependent on philosophical assumptions.

However, this definition also has significant limitations. A system may produce convincing responses without actually understanding their meaning. Joseph Weizenbaum's ELIZA program demonstrated this problem in 1966. Despite using relatively simple pattern-matching techniques, ELIZA managed to convince some users that they were interacting with an understanding and attentive conversational partner. This suggests that human judgment can be influenced by convincing behavior, even when genuine understanding is absent.

John Searle's Chinese Room argument raises a related objection. He argues that manipulating symbols according to predefined rules does not necessarily produce an understanding of their meaning. Therefore, a machine might successfully imitate intelligent communication without possessing the understanding that humans associate with intelligence.

Nevertheless, the inability to directly observe another system's internal experience makes behavioral evaluation a valuable starting point. Even when interacting with other humans, we generally infer intelligence from their actions, communication, and responses rather than directly examining their thoughts.

In conclusion, the Turing Test provides a useful operational definition of intelligence based on observable behavior. Although passing such a test does not prove consciousness or genuine understanding, it demonstrates a level of behavioral competence that should not be dismissed merely because it is produced by a machine. Therefore, the Turing Test is a reasonable criterion for evaluating one important dimension of intelligence, even if it cannot fully explain everything intelligence involves.

---

## 1.3 Aynaz Molashfi — Intelligence as the Efficiency of Learning New Skills

Intelligence is a concept whose precise definition has always been a subject of debate. Different people have proposed different criteria for identifying intelligence. For example, the Turing Test focuses on a machine's ability to communicate in such a way that a human cannot distinguish it from a real person. On the other hand, John Searle, through his Chinese Room thought experiment, argues that producing correct answers does not necessarily mean that a system truly understands them. However, François Chollet presented a different perspective in 2019. He defined intelligence based on how efficiently a system can learn new skills from limited experience. In other words, what matters is not how much a system already knows, but how quickly it can learn something new.

In my opinion, simply speaking like a human cannot be enough to prove that a machine is intelligent. For example, the ELIZA program could create conversations that resembled discussions with a psychologist by using predefined responses. However, this did not mean that it truly understood human communication. Therefore, a system may appear intelligent without actually having the ability to understand or learn.

On the other hand, Searle's perspective also faces a difficulty. Determining whether a machine truly understands the meaning of something or simply produces appropriate responses is not easy. Genuine understanding is a complex concept, and measuring it directly seems difficult.

Chollet believes that we should not focus only on the level of skill a system has achieved. Instead, we should examine how much experience and information it needed to acquire that skill. For example, a chess-playing computer may perform very well after extensive training and exposure to large amounts of data. However, this alone does not show that it can quickly learn new skills in different situations. In contrast, a child may learn the rule of a new problem after seeing only a few examples and use it to solve another problem. This ability to learn from limited experience is very important in Chollet's view.

One way to examine this perspective is through the ARC (Abstraction and Reasoning Corpus) visual puzzles, which Chollet introduced to evaluate the ability of systems to solve new problems. In these puzzles, a person or system is given several examples and must identify the hidden rule connecting them, then apply the same rule to a new example. Most humans can recognize the pattern of a problem after observing only a few examples. However, artificial intelligence systems may struggle with solving such new problems, even if they perform very well in certain specialized tasks.

In conclusion, I consider François Chollet's perspective a more suitable criterion for evaluating intelligence because, instead of focusing on imitating human behavior or the complex question of genuine understanding, it emphasizes the ability to learn and adapt to new problems. In my opinion, being intelligent does not simply mean performing well at a specific task. The ability to learn new things from limited experience and information is also important.

---

# 2. Our Group Definition of Intelligence

After examining the different perspectives on intelligence, our team developed the following definition:

> **Intelligence is the ability to learn from limited experience, identify patterns, and apply what has been learned to deal with new problems and situations. Intelligence should not be evaluated solely by correct answers or human-like behavior; the ability to adapt and perform appropriately in different situations is also important.**

Our definition combines the importance of learning and adaptation with the limitations of evaluating intelligence through behavior alone.

We believe that performing a task correctly does not necessarily demonstrate intelligence. A system should also be evaluated based on its ability to recognize patterns, learn from limited experience, and apply its knowledge to situations it has not encountered before.

# 3. Evaluating Eight Examples

Using our definition, we evaluated eight different examples to examine how well each demonstrates intelligence.

| No. | Example | Classification | Reason |
|---:|---|---|---|
| 1 | Thermostat | Non-intelligent | It only operates according to predefined settings and does not learn from new experiences or adapt to new situations. |
| 2 | Pocket Calculator | Non-intelligent | It performs calculations according to predefined instructions but cannot learn, identify patterns, or adapt to new problems. |
| 3 | Chess Engine (Beating Every Human) | Partially intelligent | It demonstrates advanced problem-solving and strategic thinking in chess, showing intelligence in a specific domain. However, its abilities are limited to chess and do not necessarily extend to learning new skills from limited experience. |
| 4 | Honeybee Colony (Choosing a Nest) | Partially intelligent | Bees use environmental information and interact as a group to choose a suitable nest, showing collective decision-making. However, this ability is mainly limited to nest selection and does not clearly demonstrate learning from limited experience or pattern identification. |
| 5 | Betty the Crow (Bending a Wire Hook) | Intelligent | Faced with a new problem, the crow made a suitable tool without being taught, demonstrating problem-solving, adaptation, and the ability to learn from limited experience. |
| 6 | Newborn Baby | Intelligent | A newborn has the ability to learn from limited experiences, recognize patterns, and gradually adapt to the surrounding environment. |
| 7 | Chatbot (Writing Fluent Essays) | Partially intelligent | It can generate fluent and coherent text, but producing good responses alone does not prove that it learns from limited experience or adapts to new situations. |
| 8 | Slime Mould (Solving a Maze) | Partially intelligent | It can respond to environmental conditions and find a suitable path, but this behavior does not necessarily demonstrate learning from limited experience or pattern identification. |

## 3.1 Discussion

These examples demonstrate why intelligence should not be evaluated using only one ability or achievement.

A chess engine can outperform humans in chess but remain limited to a specific domain. Similarly, a chatbot can generate fluent essays without necessarily demonstrating the ability to learn new skills from limited experience.

In contrast, examples such as Betty the crow and a newborn baby demonstrate learning and adaptation in response to their surroundings.

The distinction between non-intelligent, partially intelligent, and intelligent systems allows us to evaluate different levels and forms of intelligent behavior rather than treating intelligence as a simple yes-or-no property.

---

# 4. Intelligence Spectrum

The following spectrum visualizes our evaluation of the eight examples using two dimensions:

- **Adaptability:** The ability to apply knowledge in new situations.
- **Learning Ability:**  The ability to learn from limited experience and identify patterns.

The horizontal axis represents learning ability, while the vertical axis represents adaptability. The positions of the examples, along with our ELIZA-style chatbot and the human reference, illustrate our team's classifications and the differences between their abilities.

![Our Group's Intelligence Spectrum](assets/intelligence-spectrum.png)

---

**MINDLAB — Week One**

*Exploring intelligence through philosophy, definitions, and practical evaluation.*
