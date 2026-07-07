import maya.cmds as mcmd

#mcmd = Maya Command

#Window Set-Up
mcmd.window("Master's Project Custom Rigging Tool", w = 400, h = 100)

#Skeleton
mcmd.rowColumnLayout(nc = 1)
mcmd.separator(st = "none", h = 15)
mcmd.text(l = "Skeleton", fn = "boldLabelFont")
mcmd.separator(st = "none", h = 5)
mcmd.separator( st = "shelf")
mcmd.separator(st = "none", h = 5)
mcmd.rowColumnLayout(nc = 2)
mcmd.button(l = "Mirror Joints", w = 200, c = "mirrorJoints()")
mcmd.button(l = "Orient Joints", w = 200, c = "orientJoints()")

#Skin
mcmd.setParent("..")
mcmd.rowColumnLayout(nc = 1)
mcmd.separator(st = "none", h = 10)
mcmd.text(l = "Skin", fn = "boldLabelFont")
mcmd.separator(st = "none", h = 5)
mcmd.separator( st = "shelf")
mcmd.separator(st = "none", h = 5)
mcmd.rowColumnLayout(nc = 3)
mcmd.button(l = "Bind Skin", w = 133, c = "bindingSkin()")
mcmd.button(l = "Paint Skin Weights UI", w = 133, c = "skinWeightsUI()")
mcmd.button(l = "Mirror Weight Painting", w = 133, c = "mirrorWeightPaints()")

#Control Shapes
mcmd.setParent("..")
mcmd.rowColumnLayout(nc = 1)
mcmd.separator(st = "none", h = 10)
mcmd.text(l = "Mirror Control Shapes & Constraints", fn = "boldLabelFont")
mcmd.separator(st = "none", h = 5)
mcmd.separator( st = "shelf")
mcmd.separator(st = "none", h = 5)
mcmd.rowColumnLayout(nc = 1)
mcmd.button(l = "Mirror Control Shapes", w = 400, c = "mirrorControls()")

#Attribute Lock
mcmd.setParent("..")
mcmd.rowColumnLayout(nc = 1)
mcmd.separator(st = "none", h = 10)
mcmd.text(l = "Checkboxes", fn = "boldLabelFont")
mcmd.separator(st = "none", h = 5)
mcmd.separator( st = "shelf")
mcmd.separator(st = "none", h = 5)
mcmd.rowColumnLayout(nc = 1, cw = [1, 400])
mcmd.checkBox(l = "Translate", ofc = "setAttrState('translate', False)", onc = "setAttrState('translate', True)")
mcmd.checkBox(l = "Rotate", ofc = "setAttrState('rotate', False)", onc = "setAttrState('rotate', True)")
mcmd.checkBox(l = "Scale", ofc = "setAttrState('scale', False)", onc = "setAttrState('scale', True)")
mcmd.checkBox(l = "Visibility", ofc = "setAttrState('visibility', False)", onc = "setAttrState('visibility', True)")
mcmd.rowColumnLayout(nc = 2)
mcmd.button(l = "Lock", w = 200, c = "attrLockState(True)")
mcmd.button(l = "Unlock", w = 200, c = "attrLockState(False)")

mcmd.showWindow()


#Attribute Dictionary
attributeState = {"translate": False, "rotate": False, "scale": False, "visibility": False}

#Set Attribute State
def setAttrState(attr, value):
    attributeState[attr] = value

#Mirroring Joints
def mirrorJoints():
    selectedJoints = mcmd.ls(sl = True, l = True)
    for jointSelected in selectedJoints:
        leftJoint = jointSelected.replace('R_', 'L_')
        if mcmd.objExists(leftJoint):
            mcmd.delete(leftJoint) 
        mcmd.mirrorJoint(jointSelected, mb = True, myz = True, sr = ('R_', 'L_'))
        
#Orient Joints
def orientJoints():
    selectedJoints = mcmd.ls(sl = True, l = True)
    for selectedJoint in selectedJoints:
        mcmd.select(selectedJoint)
        mcmd.joint(e = True, ch = True, oj = 'xyz', sao = 'zup')
    
#Binding Skin
def bindingSkin():
    mcmd.SmoothBindSkin()

#Open Weight Painting UI
def skinWeightsUI():
    mcmd.ArtPaintSkinWeightsToolOptions()

#Mirror Weight Painting
def mirrorWeightPaints():
    mcmd.copySkinWeights(ss ='skinCluster1', ds = 'skinCluster1', mirrorMode = 'YZ')
    
#Mirror Control Shapes & Ik
def mirrorControls():
    controlShapesRight = mcmd.ls(sl = True, type = 'transform')
    for controlShape in controlShapesRight:
        controlShapeLeft = controlShape.replace('R_', 'L_')
        if mcmd.objExists(controlShapeLeft):
            mcmd.delete(controlShapeLeft)
            
        duplicateControls = mcmd.duplicate(controlShape, n = controlShapeLeft)
        mirroredControlChildren = mcmd.listRelatives(duplicateControls[0], ad = True, pa = True, type = 'transform')
        if mirroredControlChildren is not None:
            for mirroredControl in mirroredControlChildren:
                mirroredControlSplits = mirroredControl.split('|')
                mirroredControlRight = mirroredControlSplits[-1]
                mirroredControlLeft = mirroredControlRight.replace('R_', 'L_')
                mcmd.rename(mirroredControl, mirroredControlLeft)
        sclGrp = mcmd.group( em = True, world = True )
        mcmd.parent( duplicateControls[0], sclGrp )
        mcmd.setAttr( sclGrp + '.sx', - 1 )
        mcmd.parent( duplicateControls[0], world = True )
        mcmd.delete(sclGrp)
        
        #Freezes Control Shape Transforms 
        mcmd.makeIdentity(controlShapeLeft, apply = True)
        
        #Mirrors Parent Constraints of Control Shapes to Appropriate Joints
        constraintRight = mcmd.listConnections(controlShape, type = 'constraint')
        if constraintRight is not None:
            jointRight = constraintRight[0].removesuffix('_parentConstraint1')
            jointLeft = jointRight.replace('R_', 'L_')
            mcmd.parentConstraint(controlShapeLeft, jointLeft, mo = True)


#Attribute Locking/Unlocking
def attrLockState(attrLock):
    selectedControls = mcmd.ls(sl = True)
    for selectedControl in selectedControls:
        if attributeState["translate"] == True:
            mcmd.setAttr(selectedControl + ".translateX", lock = attrLock, k =  not attrLock, cb = not attrLock)
            mcmd.setAttr(selectedControl + ".translateY", lock = attrLock, k =  not attrLock, cb = not attrLock)
            mcmd.setAttr(selectedControl + ".translateZ", lock = attrLock, k =  not attrLock, cb = not attrLock)
        if attributeState["rotate"] == True:
            mcmd.setAttr(selectedControl + ".rotateX", lock = attrLock, k =  not attrLock, cb = not attrLock)
            mcmd.setAttr(selectedControl + ".rotateY", lock = attrLock, k =  not attrLock, cb = not attrLock)
            mcmd.setAttr(selectedControl + ".rotateZ", lock = attrLock, k =  not attrLock, cb = not attrLock)
        if attributeState["scale"] == True:
            mcmd.setAttr(selectedControl + ".scaleX", lock = attrLock, k =  not attrLock, cb = not attrLock)
            mcmd.setAttr(selectedControl + ".scaleY", lock = attrLock, k =  not attrLock, cb = not attrLock)
            mcmd.setAttr(selectedControl + ".scaleZ", lock = attrLock, k =  not attrLock, cb = not attrLock)
        if attributeState["visibility"] == True:
            mcmd.setAttr(selectedControl + ".visibility", lock = attrLock, k =  not attrLock, cb = not attrLock)