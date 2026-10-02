cheek_spacing=param("cheek_spacing",55.0)
cheek_width=param("cheek_width",21.6)
cheek_height=param("cheek_height",20.4)
cheek_z=param("cheek_z",49.3)
cheek_relief=param("cheek_relief",0.45)
cheek_edge_radius=param("cheek_edge_radius",0.18)
cheek_eye_spacing=param("cheek_eye_spacing",33.0)
cheek_eye_diameter=param("cheek_eye_diameter",12.672)
cheek_eye_z=param("cheek_eye_z",60.0)
cheek_eye_clearance=param("cheek_eye_clearance",0.05)
cheek_mark_pitch=param("cheek_mark_pitch",3.4)
cheek_mark_z=param("cheek_mark_z",52.0)
cheek_mark_length=param("cheek_mark_length",3.1)
cheek_mark_diameter=param("cheek_mark_diameter",0.9)
cheek_mark_tilt=param("cheek_mark_tilt",35.0)
cheek_mark_y=param("cheek_mark_y",-53.05)
c1=Pos(-cheek_spacing/2,-52.5,cheek_z)*Rot(90,0,0)*extrude(Ellipse(cheek_width/2,cheek_height/2),amount=cheek_relief)
c2=Pos(cheek_spacing/2,-52.5,cheek_z)*Rot(90,0,0)*extrude(Ellipse(cheek_width/2,cheek_height/2),amount=cheek_relief)
c1=fillet([e for e in c1.edges() if e.bounding_box().max.Y < -52.5-cheek_relief+0.001],radius=cheek_edge_radius)
c2=fillet([e for e in c2.edges() if e.bounding_box().max.Y < -52.5-cheek_relief+0.001],radius=cheek_edge_radius)
cheeks=c1+c2
marks=None
for side in (-1,1):
    for index in (-1,0,1):
        x=side*(cheek_spacing/2+index*cheek_mark_pitch)
        slash=Pos(x,cheek_mark_y,cheek_mark_z)*Rot(0,-side*cheek_mark_tilt,0)*Cylinder(cheek_mark_diameter/2,cheek_mark_length)
        marks=slash if marks is None else marks+slash
# The larger cheek deliberately overlaps the eye in projection; cut its eye-shaped seat.
for x in (-cheek_eye_spacing/2,cheek_eye_spacing/2):
    eye_seat=Pos(x,-52.45,cheek_eye_z)*Rot(90,0,0)*extrude(Circle(cheek_eye_diameter/2+cheek_eye_clearance),amount=cheek_relief+0.1)
    cheeks=cheeks-eye_seat
cheeks=cheeks-marks
cheeks.color=Color(0.97,0.58,0.68)
marks.color=Color(0.04,0.04,0.04)
publish("cheeks",cheeks,"Pink cheeks",material="pla")
publish("cheek_marks",marks,"Cheek slashes",material="pla")
