from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama
load_dotenv()


def main() -> None:
    print("Hello from langchain-course!")
    information="""
Sardar
Vallabhbhai Patel

Patel in 1949
1st Deputy Prime Minister of India
In office
15 August 1947 – 15 December 1950
President	Rajendra Prasad
Governors General	
Louis Mountbatten
C. Rajagopalachari
Prime Minister	Jawaharlal Nehru
Preceded by	Position established
Succeeded by	Morarji Desai
Union Minister of Home Affairs
In office
15 August 1947 – 15 December 1950
President	Rajendra Prasad
Governors General	Louis Mountbatten
C. Rajagopalachari
Prime Minister	Jawaharlal Nehru
Preceded by	Position established
Succeeded by	C. Rajagopalachari
Union Minister for Information and Broadcasting
In office
15 August 1947 - 01 April 1949
Preceded by	Position Established
Succeeded by	R. R. Diwakar
Personal details
Born	Vallabhbhai Jhaverbhai Patel
31 October 1875
Nadiad, Bombay Presidency, British India
Died	15 December 1950 (aged 75)
Bombay, India
Party	Indian National Congress
Spouse	Jhaverben Patel
​
​(m. 1893; died 1909)​
Children	
ManibenDahyabhai
Parents	
Jhaverbhai Patel (father)
Ladben Patel (mother)
Relatives	Vithalbhai Patel (brother)
Education	Middle Temple
Vallabhbhai Patel (31 October 1875 – 15 December 1950), commonly known as Sardar Patel,[a] was an Indian independence activist, lawyer and statesman who served as the first deputy prime minister and minister of home affairs from 1947 to 1950. He was a senior leader of the Indian National Congress, who played a significant role in the Indian independence movement and India's political integration.[1] In India and elsewhere, he was often called Sardar meaning "chief". He acted as the Home Minister during the political integration of India and the Indo-Pakistani War of 1947.[2]

Patel was born in Nadiad city (present-day Kheda district, Gujarat) and raised in the countryside of the state of Gujarat.[3] He was a successful lawyer. One of Mahatma Gandhi's earliest political lieutenants, he organised peasants from Kheda, Borsad and Bardoli in Gujarat in non-violent civil disobedience against the British Raj, becoming one of the most influential leaders in Gujarat. He was appointed as the 49th President of Indian National Congress. Under the chairmanship of Patel "Fundamental Rights and Economic Policy" resolution was passed by the Congress. Patel's position at the highest level in the Congress was largely connected with his role from 1934 onwards (when the Congress abandoned its boycott of elections) in the party organisation. Based at an apartment in Bombay, he became the Congress's main fundraiser and chairman of its Central Parliamentary Board, playing the leading role in selecting and financing candidates for the 1934 elections to the Central Legislative Assembly in New Delhi and for the provincial elections of 1936.[4] While promoting the Quit India Movement, Patel made a climactic speech to more than 100,000 people gathered at Gowalia Tank in Bombay on 7 August 1942. Historians believe that Patel's speech was instrumental in electrifying nationalists, who up to then had been sceptical of the proposed rebellion. Patel's organising work in this period is credited by historians with ensuring the success of the rebellion across India.[5]

As the first Home Minister and Deputy Prime Minister of India, Patel organised relief efforts for partition refugees fleeing to Punjab and Delhi from Pakistan and worked to restore peace. Besides those provinces that had been under direct British rule, approximately 565 self-governing princely states had been released from British suzerainty by the Indian Independence Act 1947 (10 & 11 Geo. 6. c. 30). Patel, together with Jawaharlal Nehru and Louis Mountbatten persuaded almost every princely state to accede to India.[6]

Patel's commitment to national integration in the newly independent country earned him the sobriquet "Iron Man of India".[7] He is also remembered as the "patron saint of India's civil servants" for playing a pioneering role in establishing the modern All India Services system. The Statue of Unity, the world's tallest statue which was erected by the Indian government at a cost of US$420 million, was dedicated to him on 31 October 2018 and is approximately 182 metres (597 ft) in height.[8]
    """

    summary_template = """
    given the information {information} about a person I want you to create:
    1. A short summary
    2. two interesting facts about them    
    """

    summary_prompt_template = PromptTemplate(
        input_variables=["information"], template=summary_template
    )

    #llm = ChatOpenAI(model="gpt-6.2-sol")
    llm = ChatOllama(temperature=0, model="gemma4:e4b")
    chain = summary_prompt_template | llm
    response = chain.invoke(input={"information": information})
    print(response.content)

if __name__ == "__main__":
    main()
