sports = {
    'soccer':'30%',
    'basketball':'15%',
    'tennis':'10%',
    'swimming':'8%'
}

ans = input('enter your sports:')
if ans in sports:
    print(sports.get(ans))
else:
    print(f'Sorry,{ans} is not')