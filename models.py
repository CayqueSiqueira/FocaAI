import openvino as ov
import logging

def load_models(device="CPU"):
    """Carrega e compila modelos OpenVINO."""
    core = ov.Core()
    
    # Novo modelo de detecção de rostos: face-detection-retail-0004 (mais adequado para ambientes internos multi-pessoa)
    face_model_xml = "models/intel/face-detection-retail-0004/FP16/face-detection-retail-0004.xml"
    face_model_bin = "models/intel/face-detection-retail-0004/FP16/face-detection-retail-0004.bin"
    head_pose_model_xml = "models/intel/head-pose-estimation-adas-0001/FP16/head-pose-estimation-adas-0001.xml"
    head_pose_model_bin = "models/intel/head-pose-estimation-adas-0001/FP16/head-pose-estimation-adas-0001.bin"

    face_model = core.read_model(model=face_model_xml, weights=face_model_bin)
    face_compiled_model = core.compile_model(face_model, device_name=device)
    face_input_name = face_model.input().get_any_name()
    face_shape = face_model.input().shape
    face_h, face_w = face_shape[2], face_shape[3]

    head_pose_model = core.read_model(model=head_pose_model_xml, weights=head_pose_model_bin)
    head_pose_compiled_model = core.compile_model(head_pose_model, device_name=device)
    head_pose_input_name = head_pose_model.input().get_any_name()
    head_pose_shape = head_pose_model.input().shape
    head_pose_h, head_pose_w = head_pose_shape[2], head_pose_shape[3]

    logging.info(f"Nome da entrada do modelo de detecção de rostos: {face_input_name}")
    logging.info(f"Nome da entrada do modelo de pose da cabeça: {head_pose_input_name}")
    logging.info(f"Modelos compilados para dispositivo: {device}")

    return face_compiled_model, face_input_name, face_h, face_w, head_pose_compiled_model, head_pose_input_name, head_pose_h, head_pose_w