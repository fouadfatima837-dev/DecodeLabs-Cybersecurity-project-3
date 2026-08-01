"""
DecodeLabs - Cyber Security Project 3
Phishing Awareness Analyzer
"""

import re

class PhishingAnalyzer:
    def __init__(self):
        self.suspicious__keywords=[
            "urgent",
            "verify",
            "login",
            "password",
            "bank",
            "winner",
            "free",
            "gift",
            "click here",
            "limited time",
            "update account",
            "confirm",
            "security alert",
            "bitcoin",
            "crypto",
            "wire transfer",
            "invoice",
            "payment",
        ]
        
    def analyze(self,message):
        
        score=0
        red_flags=[]
        
        #________________________________________
        # Check suspicious keywords
        #_________________________________________
        for keyword in self.suspicious__keywords:
            if keyword.lower() in message.lower():
                score+=1
                red_flags.append(f"Suspecious keyword detected: '{keyword}'")
                
        #_____________________________________
        # Check URLs
        #______________________________________
        urls= re.findall(r'https?://\S+|ww\.\S+',message)
        
        if urls:
            score+=2
            red_flags.append("Contains Clickable URL(s).")
            
            for url in urls:
                if '@' in url:
                    score +=2
                    red_flags.append(f"URL contins '@' symbol: {url}")
                    
                if len(url)>50:
                    score +=1
                    red_flags.append("Long suspecious URL detected")
                
                if url.count("-")>=2:
                    score +=1
                    red_flags.append("URL contains multiple hyphens")
                    
        
        #____________________________________
        # Email Detection
        #_____________________________________
        
        emails = re.findall(r'\S+@\S+',message)
        
        for email in emails:
            if any(domain in email.lower() for domain in [
                "gmail.com",
                "yahoo.com",
                "outlook.com"
            ] ):
                score +=1
                red_flags.append(
                    f"Uses public email service: {email}"
                )
                
        #___________________________________
        # Excessive Exclamation Marks
        #____________________________________
        
        if message.count("!") >=3:
            score +=1
            red_flags.append("Too many exclamation marks")
            
        #_____________________________________
        #  All CAPS Detection
        #______________________________________
        
        words= message.split()
        
        caps=0
        for word in words:
            if len(word) >3 and word.isupper():
                caps +=1
                
        if caps >= 3:
            score +=1
            red_flags.append("Excessive CAPITAL LETTERS used")
            
        
        #___________________________________
        # Final Result
        #____________________________________
        
        if score>= 7:
            verdict = "HIGH RISK PHISHING"
        elif score >=4:
            verdict ="SUSPICIOUS"
        else:
            verdict="LICKELY SAFE"
            
        return verdict, score, red_flags 
    
def main():
    analyzer = PhishingAnalyzer()
    
    print("="*60)
    print("     PHISHING AWARENESS ANALYZER")
    print("="*60)
    
    message=input("\nPaste Email or message\n\n")
    
    verdict,score,flags=analyzer.analyze(message)
    
    print("\n"+ "="*60)
    print("ANALYSIS REPORT")
    print("="*60)
    
    print(f"Risk Score : {score}")
    print(f"Verdict :{verdict}")
    
    print("\nRed Flags Found:")
    
    if flags:
        for i, flag in enumerate(flags,start=1):
            print(f"{i}.{flag}")
        else:
            print("No obvious phishing indicators detected.")
            
        print("\nSecurity Advice:")
        
        if verdict !="LIKELY SAFE":
            print("- Do Not Click suspecious links.")
            print("- Do Not Share passwords or OTPs.")
            print("- Verify sender identity.")
            print("- Report the same as phishing")
        else:
            print("- No major phishing signs detected.")
            print("- Continue verifying sender authenticity.")
            
if __name__=="__main__":
    main()
        
    
            
            
            