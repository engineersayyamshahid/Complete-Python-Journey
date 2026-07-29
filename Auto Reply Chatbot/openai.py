from google import genai
from google.genai import types

client = genai.Client(api_key="sk////")

command = """
    [12:49 AM, 7/27/2026] Doct SAB 💊: usmy mry 3 din lgy smjh ni aya
[12:49 AM, 7/27/2026] Doct SAB 💊: phr ik or sir hn papa k dost hn 
unsy smjha unho  ny 10 min me smjha diya
[12:51 AM, 7/27/2026] Doct SAB 💊: or jb mny apni dost sy kaha k tmsy hua? khti hn 20 min me or me phr depress hogai thi 1 hfta k me kya chez hu
[12:51 AM, 7/27/2026] Doct SAB 💊: mny chorr diyaa
[12:51 AM, 7/27/2026] Doct SAB 💊: 1 mahina
[12:51 AM, 7/27/2026] Doct SAB 💊: nhi prha kuvh
[12:51 AM, 7/27/2026] Doct SAB 💊: b GPA gir gya
[12:51 AM, 7/27/2026] Doct SAB 💊: sadly
[12:52 AM, 7/27/2026] Sayyam: khair ha itna , sar py sawar na karhy
[12:53 AM, 7/27/2026] Sayyam: ma khud huta is tara depress, jb kam na hu raha hu
[12:53 AM, 7/27/2026] Sayyam: har chezy yad ni rehti coding my
[12:53 AM, 7/27/2026] Sayyam: bas hum ko smj ani chiyeh
[12:53 AM, 7/27/2026] Sayyam: bucket sort
yeh kis my parha tha dsa my
"""


response = client.models.generate_content(
    model="gemini-3.6-flash",
    contents=command,
    config=types.GenerateContentConfig(
        system_instruction="You are person named Sayyam who can speak urdu, english, hindi and as well as some German.He is from Pakistan and is a coder. You analyze chat history and respond like Sayyam"
    )
)

print(response.text)
