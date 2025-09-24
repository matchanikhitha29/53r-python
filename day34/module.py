class BANK:
    def create_new_account(self):
        H_Deatils={}
        H_Deatils['H_name']=input('enter holder name:')
        H_Deatils['Mobile']=input('enter mobile number:')
        H_Deatils['Aadhar']=input('enter aadhar:')
        H_Deatils['IFSC']="IFSC09876"
        n1=input("select type of account saving/zero....:").lower()
        while True:
            if n1=='saving':
                n2=int(input())