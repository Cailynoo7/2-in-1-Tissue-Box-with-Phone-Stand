eye_spacing=param("face_eye_spacing",33.0)
eye_diameter=param("face_eye_diameter",10.56)
eye_z=param("face_eye_z",60.0)
mouth_width=param("face_mouth_width",11.0)
mouth_z=param("face_mouth_z",46.0)
mouth_stroke=param("face_mouth_stroke",2.0)
mouth_depth=param("face_mouth_depth",0.7)
mouth_dip=param("face_mouth_dip",3.0)
face_depth=param("face_relief",0.65)
blush_mark_length=param("face_blush_mark_length",3.1)
blush_mark_diameter=param("face_blush_mark_diameter",0.9)
blush_mark_center_x=param("face_blush_mark_center_x",28.5)
blush_mark_z=param("face_blush_mark_z",52.0)
blush_mark_pitch=param("face_blush_mark_pitch",3.4)
blush_mark_tilt=param("face_blush_mark_tilt",35.0)
blush_mark_row_slope=param("face_blush_mark_row_slope",0.3)
left=Pos(-eye_spacing/2,-52.5,eye_z)*Rot(90,0,0)*extrude(Circle(eye_diameter/2),amount=face_depth)
right=Pos(eye_spacing/2,-52.5,eye_z)*Rot(90,0,0)*extrude(Circle(eye_diameter/2),amount=face_depth)
mouth_center_y=-52.5-mouth_depth/2 # shell front face is at y=-52.5
start=(-mouth_width/2,mouth_center_y,mouth_z)
mid=(0,mouth_center_y,mouth_z-mouth_dip)
end=(mouth_width/2,mouth_center_y,mouth_z)
smile_path=ThreePointArc(start,mid,end)
smile_profile=Plane(origin=start,x_dir=(0,1,0),z_dir=(0.85,0,-0.53))*Ellipse(mouth_depth/2,mouth_stroke/2)
smile=sweep(smile_profile,path=smile_path)
black=left+right+smile
for side in (-1,1):
    for index in (-1,0,1):
        radial_offset=index*blush_mark_pitch
        slash=Pos(side*(blush_mark_center_x+radial_offset),-53.55,blush_mark_z-radial_offset*blush_mark_row_slope)*Rot(0,-side*blush_mark_tilt,0)*Cylinder(blush_mark_diameter/2,blush_mark_length)
        black=black+slash
black.color=Color(0.04,0.04,0.04)
publish("face_black",black,"Eyes smile and blush",material="pla")