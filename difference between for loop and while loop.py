Farqiga Guud
For Loop	While Loop
Waxaa la adeegsadaa marka tirada wareegyada la ogyahay.	Waxaa la adeegsadaa marka shuruud socodsiin loo baahan yahay.
Badanaa waxa lala isticmaalaa range() ama walxo la tirin karo.	Waxa uu ku xiranyahay condition (True/False).
Waa mid kooban oo caddeynaya inta jeer.	Waa mid dabacsan oo socon kara ilaa shuruud buuxsanto.

👉 Marka la soo koobo:

For loop = marka aad hore u taqaanid tirada wareegyada.

While loop = marka aad rabto inuu socdo ilaa shuruud la buuxiyo.
🔹 Waa maxay For Loop?

For loop waa wareeg (loop) lagu celiyo code tiro go’an oo jeer, ama lagu dhex maro walxo (list, string, tuple, iwm).
Waxaa badanaa loo adeegsadaa marka aad hore u taqaanid inta jeer uu ku celinayo.for variable in sequence:
    
for variable in sequence:
    # code la fulinayo
variable → magac ku meel gaar ah oo matalaya hal shay markasta.

sequence → taxane (sida range, list, string, iwm).
####
          +-------------------+
          |  Bilow (start)    |
          +-------------------+
                     |
                     v
          +-------------------+
          | Qaado walax cusub |
          |  sequence / range |
          +-------------------+
                     |
                     v
          +-------------------+
          |  Fuliso code-ka   |
          +-------------------+
                     |
                     v
          +-------------------+
          |  Wax walba la maray? ---- No ----> Dib ugu noqo |
          +-------------------+                          ^
                     |                                    |
                    Yes                                   |
                     v                                    |
          +-------------------+                           |
          |   Dhamaad loop    | <-------------------------+
          +-------------------+
