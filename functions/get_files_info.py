import os

def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        abs_working_dir =  os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abs_working_dir, directory))
        # Will be True or False
        valid_target_dir = os.path.commonpath([abs_working_dir, target_dir]) == abs_working_dir

        if valid_target_dir is False:
            return (f'Error: Cannot list "{directory}" as it is outside the permitted working directory')
        if os.path.isdir(target_dir) is False:
            return (f'Error: "{directory}" is not a directory')
        if valid_target_dir is True:
            #return (f'Success: "{directory}" is within the working directory')
        
        #list the files
            files_info = []
            for filename in os.listdir(target_dir):
                name = filename
                file_size = os.path.getsize(os.path.join(target_dir, filename))
                is_dir = os.path.isdir(os.path.join(target_dir, filename))

                formatted_line = (f'- {name}: file_size={file_size} bytes, is_dir={is_dir}')
                files_info.append(formatted_line)

            return "\n".join(files_info)
    
    except Exception as e:
        return (f"Error: {e}")
    

    
    