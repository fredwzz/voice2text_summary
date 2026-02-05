using UnityEditor;
using UnityEngine;
/// <summary>
/// 用于增加[DisplayOnly]指令,
/// 作用：当给public变量添加[DisplayOnly]时，该变量在Inspector视图中变为只读状态，不嫩在该视图中编辑
/// </summary>
[CustomPropertyDrawer(typeof(DisplayOnly))]
public class ReadOnlyDrawer : PropertyDrawer
{
    public override float GetPropertyHeight(SerializedProperty property, GUIContent label)
    {
        return EditorGUI.GetPropertyHeight(property, label, true);
    }
    public override void OnGUI(Rect position, SerializedProperty property, GUIContent label)
    {
        GUI.enabled = false;
        EditorGUI.PropertyField(position, property, label, true);
        GUI.enabled = true;
    }
}