from pyscript import document, display


def Submit_Intrams(e): #To trigger the line of code using the button py-click.
    Regis = document.getElementById("Regis").value #To get the user's input using the getelementbyid().value method whether they registered or no.
    MedClear = document.getElementById("MedClear").value #To get the user's input using the getelementbyid().value method whether they gave their medical clearance or no.
    Grade = document.getElementById("Grade").value #To get the user's input using the getelementbyid().value method on what grade the user is based on the data they inputed.
    Section = document.getElementById("Section").value #To get the user's input using the getelementbyid().value method on what section the user is based on the data they inputed.
    if Regis == "Regis_Yes": #If the user answered yes that they registered online then the following chain of code will trigger.
        if MedClear == "MedClear_Yes": #After checking if the user registered (clicking yes) then if they inputted yes that they gave the medical clearance, then the following chain of code will trigger.

            if Grade == "Grade_Seven" or Grade == "Grade_Eight" or Grade == "Grade_Nine":
                if Section == "Section_Ruby":
                    SignUp_Message = "You are part of the Junior division - Blue bears"
                    display(SignUp_Message, target="Signup")
                if Section == "Section_Emerald":
                    SignUp_Message = "You are part of the Junior division - Green Hornets"
                    display(SignUp_Message, target="Signup")
                if Section == "Section_Sapphire":
                    SignUp_Message = "You are part of the Junior division - Yellow Tigers"
                    display(SignUp_Message, target="Signup")
                if Section == "Section_Topaz":
                    SignUp_Message = "You are part of the Junior division - Red Bulldogs"
                    display(SignUp_Message, target="Signup")
            #If the user is below grade 10 (based on the data they inputed), then the code will check the section of the user. This will make them part of the junior division and lets them know their team based on the section inputted.
            elif Grade == "Grade_Ten":
                if Section == "Section_Ruby":
                    SignUp_Message = "You are part of the Senior division - Blue bears"
                    display(SignUp_Message, target="Signup")
                if Section == "Section_Emerald":
                    SignUp_Message = "You are part of the Senior division - Green Hornets"
                    display(SignUp_Message, target="Signup")
                if Section == "Section_Sapphire":
                    SignUp_Message = "You are part of the Senior division - Yellow Tigers"
                    display(SignUp_Message, target="Signup")
                if Section == "Section_Topaz":
                    SignUp_Message = "You are part of the Senior division - Red Bulldogs"
                    display(SignUp_Message, target="Signup")
            #If the user inputted that they are grade 10, it will trigger that they are part of the senior division, then the code will check the section of the user. This will let them know their team based on the section inputted.

        elif MedClear == "MedClear_no":
            SignUp_Message = "Give your medical clearance to your PE teacher!"
            display(SignUp_Message, target="Signup")
            #If the user inputted no that they didn't give yet the medical clearance, then this message will trigger and stop the chain of code here.

    elif Regis == "Regis_No":
        SignUp_Message = "Register online now!"
        display(SignUp_Message, target="Signup")
        #If the user inputted no tht they didn't register online yet, then this message will trigger and stop the chain of code here.



