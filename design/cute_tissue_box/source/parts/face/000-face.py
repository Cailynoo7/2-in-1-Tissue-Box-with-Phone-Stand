eye_spacing=param("face_eye_spacing",33.0)
eye_diameter=param("face_eye_diameter",12.672)
eye_z=param("face_eye_z",60.0)
mouth_width=param("face_mouth_width",11.0)
mouth_z=param("face_mouth_z",46.0)
mouth_stroke=param("face_mouth_stroke",2.0)
mouth_depth=param("face_mouth_depth",0.7)
mouth_dip=param("face_mouth_dip",3.0)
face_depth=param("face_relief",0.65)
eye_edge_radius=param("face_eye_edge_radius",0.48)
mouth_tip_radius=param("face_mouth_tip_radius",0.24)
left=Pos(-eye_spacing/2,-52.5,eye_z)*Rot(90,0,0)*extrude(Circle(eye_diameter/2),amount=face_depth)
right=Pos(eye_spacing/2,-52.5,eye_z)*Rot(90,0,0)*extrude(Circle(eye_diameter/2),amount=face_depth)
left=fillet([e for e in left.edges() if e.bounding_box().max.Y < -52.5-face_depth+0.001],radius=eye_edge_radius)
right=fillet([e for e in right.edges() if e.bounding_box().max.Y < -52.5-face_depth+0.001],radius=eye_edge_radius)
# A single circular centerline gives a symmetric smile. Its round-ended 2D
# offset replaces the narrow swept tip, so the front rim can take a larger fillet.
path_half_width=(mouth_width-mouth_stroke)/2
smile_path=ThreePointArc((-path_half_width,-52.5,mouth_z),(0,-52.5,mouth_z-mouth_dip),(path_half_width,-52.5,mouth_z))
smile_outline=offset(smile_path,amount=mouth_stroke/2,kind=Kind.ARC,side=Side.BOTH)
smile_section=make_face(smile_outline)
smile=extrude(smile_section,amount=mouth_depth,dir=(0,-1,0))
smile_front_edges=[e for e in smile.edges() if e.bounding_box().max.Y < -52.5-mouth_depth+0.001]
smile=fillet(smile_front_edges,radius=mouth_tip_radius)
black=left+right+smile
black.color=Color(0.04,0.04,0.04)
publish("face_black",black,"Eyes smile and blush",material="pla")