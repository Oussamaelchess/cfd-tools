#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Interactive NACA Profile Generator with Solid STL/DAT Export - CFD Edition
Based on MiroslavKabat's approach for solid 3D generation
"""

import sys
import os
import math

# ============================================================================
# INTERACTIVE USER INPUT SECTION
# ============================================================================

def get_user_input():
    """
    Interactive menu to gather all NACA profile parameters from user
    """
    print("\n" + "="*70)
    print("NACA AIRFOIL PROFILE GENERATOR - CFD EDITION")
    print("="*70 + "\n")
    
    params = {}
    
    # Get NACA number
    while True:
        naca_num = input("Enter NACA profile number (4 digits, e.g., 2412): ").strip()
        if len(naca_num) == 4 and naca_num.isdigit():
            params['naca_number'] = naca_num
            break
        print("❌ Invalid! Please enter 4 digit NACA number.\n")
    
    # Get chord length
    while True:
        try:
            chord = float(input("Enter chord length (meters, e.g., 1.0): "))
            if chord > 0:
                params['chord_length'] = chord
                break
            print("❌ Chord length must be positive.\n")
        except ValueError:
            print("❌ Invalid input! Enter a number.\n")
    
    # Get angle of attack
    while True:
        try:
            aoa = float(input("Enter angle of attack (degrees, e.g., 5.0): "))
            params['angle_of_attack'] = aoa
            break
        except ValueError:
            print("❌ Invalid input! Enter a number.\n")
    
    # Get number of points
    while True:
        try:
            n_points = int(input("Enter number of points along chord (e.g., 150): "))
            if n_points > 10:
                params['num_points'] = n_points
                break
            print("❌ Number of points must be > 10.\n")
        except ValueError:
            print("❌ Invalid input! Enter an integer.\n")
    
    # Get output format
    print("\nOutput Format Options:")
    print("  1 = DAT (for CFD meshers like Gmsh, ANSYS)")
    print("  2 = STL (solid 3D model)")
    print("  3 = Both DAT and STL")
    while True:
        format_choice = input("Select output format (1, 2, or 3): ").strip()
        if format_choice in ['1', '2', '3']:
            formats = {
                '1': ['dat'],
                '2': ['stl'],
                '3': ['dat', 'stl']
            }
            params['output_formats'] = formats[format_choice]
            break
        print("❌ Invalid choice! Enter 1, 2, or 3.\n")
    
    # Get 3D extrusion length (if STL selected)
    if 'stl' in params['output_formats']:
        while True:
            try:
                length_3d = float(input("Enter 3D extrusion length (meters, e.g., 1.0): "))
                if length_3d > 0:
                    params['extrusion_length'] = length_3d
                    break
                print("❌ Length must be positive.\n")
            except ValueError:
                print("❌ Invalid input! Enter a number.\n")
    else:
        params['extrusion_length'] = None
    
    return params


def print_summary_table(params):
    """
    Display a formatted table of all user choices
    """
    print("\n" + "="*70)
    print("CONFIGURATION SUMMARY")
    print("="*70)
    print(f"{'Parameter':<30} {'Value':<40}")
    print("-"*70)
    print(f"{'NACA Profile':<30} {params['naca_number']:<40}")
    print(f"{'Chord Length (m)':<30} {params['chord_length']:<40.4f}")
    print(f"{'Angle of Attack (°)':<30} {params['angle_of_attack']:<40.2f}")
    print(f"{'Number of Points':<30} {params['num_points']:<40}")
    print(f"{'Output Format(s)':<30} {', '.join(params['output_formats']).upper():<40}")
    if params['extrusion_length']:
        print(f"{'3D Extrusion Length (m)':<30} {params['extrusion_length']:<40.4f}")
    print("="*70 + "\n")


def validate_user_confirmation():
    """
    Ask user for confirmation with retry logic
    """
    while True:
        confirm = input("✓ Confirm these settings? (yes/no): ").strip().lower()
        if confirm in ['yes', 'y']:
            return True
        elif confirm in ['no', 'n']:
            return False
        print("❌ Please enter 'yes' or 'no'.\n")


def get_modified_value(param_name, current_value, param_type=float):
    """
    Ask user to modify a specific parameter or skip
    """
    prompt = f"Enter new {param_name} (or press ENTER to keep '{current_value}'): "
    user_input = input(prompt).strip()
    
    if user_input == "":
        return current_value
    
    try:
        return param_type(user_input)
    except ValueError:
        print(f"❌ Invalid input! Keeping original value: {current_value}\n")
        return current_value


def interactive_parameter_loop():
    """
    Main loop: Get input → Show table → Ask confirmation → Modify or proceed
    """
    params = get_user_input()
    
    while True:
        print_summary_table(params)
        
        if validate_user_confirmation():
            print("✓ Settings confirmed! Proceeding with profile generation...\n")
            return params
        
        # If not confirmed, ask what to modify
        print("\nWhich parameter would you like to change?")
        print("  1 = NACA Number")
        print("  2 = Chord Length")
        print("  3 = Angle of Attack")
        print("  4 = Number of Points")
        print("  5 = Output Format(s)")
        print("  6 = 3D Extrusion Length")
        print("  0 = Start Over")
        
        choice = input("\nSelect parameter to modify (0-6): ").strip()
        
        if choice == '1':
            while True:
                naca = input("Enter NACA number (4 digits): ").strip()
                if len(naca) == 4 and naca.isdigit():
                    params['naca_number'] = naca
                    break
                print("❌ Invalid NACA number!\n")
        
        elif choice == '2':
            params['chord_length'] = get_modified_value("chord length", params['chord_length'], float)
        
        elif choice == '3':
            params['angle_of_attack'] = get_modified_value("angle of attack", params['angle_of_attack'], float)
        
        elif choice == '4':
            params['num_points'] = get_modified_value("number of points", params['num_points'], int)
        
        elif choice == '5':
            print("Format Options: 1=DAT, 2=STL, 3=Both")
            fmt = input("Enter choice (1, 2, or 3): ").strip()
            formats = {'1': ['dat'], '2': ['stl'], '3': ['dat', 'stl']}
            if fmt in formats:
                params['output_formats'] = formats[fmt]
        
        elif choice == '6':
            if 'stl' in params['output_formats']:
                params['extrusion_length'] = get_modified_value(
                    "extrusion length", 
                    params['extrusion_length'], 
                    float
                )
            else:
                print("⚠️ STL format not selected. Skipping extrusion length.\n")
        
        elif choice == '0':
            print("Starting over...\n")
            params = get_user_input()
        
        else:
            print("❌ Invalid choice!\n")
        
        print()


# ============================================================================
# NACA GENERATION CLASSES (from MiroslavKabat's approach)
# ============================================================================

class CVertex(object):
    """3D Vertex class"""
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z


class CTriangle(object):
    """Triangle class with normal vector calculation"""
    def __init__(self, vertices):
        self.vertices = vertices
        self.UpdateVectors()

    def UpdateVectors(self):
        """Calculate normal vector using cross product"""
        ver = self.vertices
        if len(ver) == 3:
            u = []
            u.append(ver[1].x - ver[0].x)
            u.append(ver[1].y - ver[0].y)
            u.append(ver[1].z - ver[0].z)
            
            v = []
            v.append(ver[2].x - ver[0].x)
            v.append(ver[2].y - ver[0].y)
            v.append(ver[2].z - ver[0].z)

            w = []
            w.append(u[1] * v[2] - u[2] * v[1])
            w.append(u[2] * v[0] - u[0] * v[2])
            w.append(u[0] * v[1] - u[1] * v[0])

            self.i = w[0]
            self.j = w[1]
            self.k = w[2]


class CNACA(object):
    """NACA profile generator"""
    def __init__(self, foil, nPts, length, chordLength, angle):
        self.foil = foil
        self.nPts = nPts
        self.length = length
        self.angle = (-1) * angle
        self.chordLength = chordLength
        self.vertices = []
        
        self.m = float(int(str(foil)[0]))/100  # max camber
        self.p = float(int(str(foil)[1]))/10   # chordwise position of max camber
        self.t = float(int(str(foil)[2:]))/100 # thickness

        self.updateVertices()
        
    def updateVertices(self):
        """Generate NACA profile coordinates"""
        nPts = self.nPts
        length = self.length
        angle = self.angle
        m = self.m
        p = self.p
        t = self.t

        verticesFrontTop = []
        verticesFrontBot = []
        verticesBackTop = []
        verticesBackBot = []

        for i in range(0, nPts + 1):
            # Half-cosine based spacing for better CFD mesh
            xpos = 1 - math.cos((i) * (math.pi / 2 / nPts))    
            
            x = xpos
            xc = xpos
            # Thickness distribution
            yt = 5 * t * (0.2969*(x**0.5)-0.126*(x**1)-0.3516*(x**2.0)+0.2843*(x**3.0)-0.1015*(x**4.0))

            if p != 0 and m != 0:
                if xc <= p:
                    yc = m/(0+p)**2 * (2*p*x-x**2)
                    dycdx = 2*m/((0+p)**2)*(p-xpos)
                else:
                    yc = m/(1-p)**2 * ((1-2*p)+2*p*x-x**2)
                    dycdx = 2*m/((1-p)**2)*(p-xpos)
            else:
                yc = 0
                dycdx = 0

            atandydx = math.atan(dycdx)
            
            # Upper and lower surface coordinates
            xd = xc + yt * math.sin(atandydx)
            yd = yc - yt * math.cos(atandydx)
            xu = xc - yt * math.sin(atandydx)
            yu = yc + yt * math.cos(atandydx)

            verticesFrontTop.append(CVertex(xu, yu, length/2.0))
            verticesFrontBot.append(CVertex(xd, yd, length/2.0))
            verticesBackTop.append(CVertex(xu, yu, -length/2.0))
            verticesBackBot.append(CVertex(xd, yd, -length/2.0))
        
        # Sort bottom vertices to ensure proper connectivity
        verticesFrontBot = sorted(verticesFrontBot, key=lambda vertex: vertex.x, reverse=True)
        verticesBackBot = sorted(verticesBackBot, key=lambda vertex: vertex.x, reverse=True)

        # Combine vertices for both faces
        verticesFront = []
        verticesFront.extend(verticesFrontBot)
        verticesFront.extend(verticesFrontTop[1:])
        
        verticesBack = []
        verticesBack.extend(verticesBackBot)
        verticesBack.extend(verticesBackTop[1:])
        
        listVertices = [verticesFront, verticesBack]
        self.vertices = listVertices
        
        self.transSize()
        self.transRot()

    def transSize(self):
        """Scale vertices by chord length"""
        for lsVer in self.vertices:
            for ver in lsVer:
                ver.x = ver.x * self.chordLength
                ver.y = ver.y * self.chordLength

    def transRot(self):
        """Rotate vertices by angle of attack"""
        angleRad = self.angle / 180.0 * math.pi
        for lsVer in self.vertices:
            for ver in lsVer:
                newX = ver.x * math.cos(angleRad) - ver.y * math.sin(angleRad)
                newY = ver.x * math.sin(angleRad) + ver.y * math.cos(angleRad)
                ver.x = newX
                ver.y = newY


def triangleGenerator(VerFs, VerBs):
    """Generate triangles for solid airfoil (front and back faces + sides)"""
    triangles = []
    i = 0
    for verF in VerFs:
        # Front face triangles
        vertices = []
        vertices.append(verF)
        if i + 1 == len(VerFs):
            vertices.append(VerBs[0])
        else:
            idx = i + 1 
            vertices.append(VerBs[idx])
        vertices.append(VerBs[i])
        triangles.append(CTriangle(vertices))

        # Back face triangles
        vertices = []
        vertices.append(verF)
        if i + 1 == len(VerFs):
            vertices.append(VerFs[0])
            vertices.append(VerBs[0])
        else:
            idx = i + 1 
            vertices.append(VerFs[idx])
            vertices.append(VerBs[idx])
        triangles.append(CTriangle(vertices))

        # Side triangles (leading edge cap)
        if i >= len(VerFs) / 2.0:
            pass
        else:
            vertices = []
            vertices.append(verF)
        
            idxO = len(VerFs)-1-i
            idx1 = len(VerFs)-2-i
            
            vertices.append(VerFs[idxO])
            vertices.append(VerFs[idx1])
            triangles.append(CTriangle(vertices))
        
        if i + 2 >= len(VerFs) / 2.0:
            pass
        else:
            vertices = []
            vertices.append(verF)
        
            idxO = i + 1
            idx1 = len(VerFs)-2-i
            
            vertices.append(VerFs[idx1])
            vertices.append(VerFs[idxO])
            triangles.append(CTriangle(vertices))

        # Side triangles (back face)
        if i >= len(VerBs) / 2.0:
            pass
        else:
            vertices = []
            vertices.append(VerBs[i])
        
            idxO = len(VerBs)-1-i
            idx1 = len(VerBs)-2-i
            
            vertices.append(VerBs[idx1])
            vertices.append(VerBs[idxO])
            triangles.append(CTriangle(vertices))
        
        if i + 2 >= len(VerBs) / 2.0:
            pass
        else:
            vertices = []
            vertices.append(VerBs[i])
        
            idxO = i + 1
            idx1 = len(VerBs)-2-i
            
            vertices.append(VerBs[idxO])           
            vertices.append(VerBs[idx1])
            triangles.append(CTriangle(vertices))

        i = i + 1 
    return triangles


# ============================================================================
# EXPORT FUNCTIONS
# ============================================================================

def export_dat(vertices_front, chord_length, filename):
    """
    Export profile to DAT format (standard for CFD)
    Extracts 2D profile from 3D vertices
    """
    # Extract unique 2D profile from front vertices
    profile_2d = []
    for vertex in vertices_front:
        profile_2d.append((vertex.x, vertex.y))
    
    with open(filename, 'w') as f:
        f.write(f"NACA Profile - Chord {chord_length}m\n")
        for x, y in profile_2d:
            f.write(f"{x:.10f} {y:.10f}\n")
    
    print(f"✓ DAT file exported: {filename}")


def export_stl(triangles, filename):
    """
    Export solid airfoil to STL format (ASCII)
    """
    with open(filename, 'w') as f:
        f.write('solid NACA_Airfoil\n')
        
        for tri in triangles:
            f.write(' facet normal {0:.6e} {1:.6e} {2:.6e}\n'.format(tri.i, tri.j, tri.k))
            f.write('     outer loop\n')
            for ver in tri.vertices:
                f.write('         vertex {0:.6e} {1:.6e} {2:.6e}\n'.format(ver.x, ver.y, ver.z))
            f.write('     endloop\n')
            f.write(' endfacet\n')
        
        f.write('endsolid NACA_Airfoil\n')
    
    print(f"✓ STL file exported: {filename}")


# ============================================================================
# MAIN EXECUTION
# ============================================================================

if __name__ == "__main__":
    # Get validated parameters from user
    profile_params = interactive_parameter_loop()
    
    # Extract parameters
    naca_number = profile_params['naca_number']
    nPts = profile_params['num_points']
    chord_length = profile_params['chord_length']
    angle_of_attack = profile_params['angle_of_attack']
    extrusion_length = profile_params['extrusion_length']
    output_formats = profile_params['output_formats']
    
    print("\n" + "="*70)
    print("GENERATING NACA PROFILE...")
    print("="*70 + "\n")
    
    # Generate NACA profile 
    naca_profile = CNACA(naca_number, nPts, extrusion_length, chord_length, angle_of_attack)
    
    # Generate triangles for solid model
    triangles = triangleGenerator(naca_profile.vertices[0], naca_profile.vertices[1])
    
    # Create output directory
    output_dir = "naca_profiles"
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    # Generate base filename
    base_filename = f"NACA{naca_number}_AoA{angle_of_attack}_chord{chord_length}"
    
    # Export files
    if 'dat' in output_formats:
        dat_file = os.path.join(output_dir, f"{base_filename}.dat")
        export_dat(naca_profile.vertices[0], chord_length, dat_file)
    
    if 'stl' in output_formats:
        stl_file = os.path.join(output_dir, f"{base_filename}.stl")
        export_stl(triangles, stl_file)
    
    print("\n" + "="*70)
    print("✓ PROFILE GENERATION COMPLETE!")
    print(f"  Output directory: {output_dir}/")
    print("="*70 + "\n")
