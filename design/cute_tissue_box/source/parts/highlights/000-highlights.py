highlight_diameter=param("highlight_diameter",2.4)
highlight_z=param("highlight_z",61.3)
highlight_offset=param("highlight_offset",14.8)
highlight_relief=param("highlight_relief",0.3)
h1=Pos(-highlight_offset,-53.15,highlight_z)*Rot(90,0,0)*extrude(Circle(highlight_diameter/2),amount=highlight_relief)
h2=Pos(18.2,-53.15,highlight_z)*Rot(90,0,0)*extrude(Circle(highlight_diameter/2),amount=highlight_relief)
accents=h1+h2
accents.color=Color(1,1,1)
publish("eye_highlights",accents,"Eye highlights",material="pla")