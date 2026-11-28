# ROS-02 英文骨架（原文分块 + 译文空位）

这份文件只有英文原文与编号，供翻译使用：

- `[n] 英文`：一个待翻译的小块。译文写在紧随其后的 `> [n] 〔译〕` 处。
- `> 〔C3 说明〕`：一段代码后的一句中英对照说明位。
- `> 〔……〕` 的其他行是编者注，不用翻译。
- 编号在每篇（`## k.`）内从 `[1]` 开始，六篇互不干扰；**每次只把一篇粘给 Gemini**。
- 给 Gemini 的提示词见同目录 `ROS-02_双语材料提示词.md`。


## 1. Creating a workspace

> 原文：https://docs.ros.org/en/jazzy/Tutorials/Beginner-Client-Libraries/Creating-A-Workspace/Creating-A-Workspace.html

[1] **Goal:** Create a workspace and learn how to set up an overlay for development and testing.

> [1] 〔译〕

[2] **Tutorial level:** Beginner

> [2] 〔译〕

[3] **Time:** 20 minutes

> [3] 〔译〕

### 1.1 Background

[4] A workspace is a directory containing ROS 2 packages. Before using ROS 2, it's necessary to source your ROS 2 installation workspace in the terminal you plan to work in. This makes ROS 2's packages available for you to use in that terminal.

> [4] 〔译〕

[5] You also have the option of sourcing an "overlay" - a secondary workspace where you can add new packages without interfering with the existing ROS 2 workspace that you're extending, or "underlay". Your underlay must contain the dependencies of all the packages in your overlay. Packages in your overlay will override packages in the underlay.

> [5] 〔译〕

[6] It's also possible to have several layers of underlays and overlays, with each successive overlay using the packages of its parent underlays.

> [6] 〔译〕

### 1.2 Prerequisites

[7] * ROS 2 installation

> [7] 〔译〕

[8] * colcon installation

> [8] 〔译〕

[9] * git installation（https://git-scm.com/book/en/v2/Getting-Started-Installing-Git）

> [9] 〔译〕

[10] * turtlesim installation

> [10] 〔译〕

[11] * Have rosdep installed

> [11] 〔译〕

[12] * SFU guide for Linux/Unix（https://www2.cs.sfu.ca/~ggbaker/reference/unix/）

> [12] 〔译〕

[13] * Ubuntu Linux command-line guide for beginners（https://ubuntu.com/desktop/docs/en/latest/tutorial/the-linux-command-line-for-beginners/）

> [13] 〔译〕

[14] * Understanding of basic terminal commands

> [14] 〔译〕

[15] * Text editor of your choice

> [15] 〔译〕

### 1.3 Tasks

#### 1.3.1 Source ROS 2 environment

[16] Your main ROS 2 installation will be your underlay for this tutorial. (Keep in mind that an underlay does not necessarily have to be the main ROS 2 installation.)

> [16] 〔译〕

[17] Depending on how you installed ROS 2 (from source or binaries), and which platform you're on, your exact source command will vary:

> [17] 〔译〕

> 〔原文此处有 Linux / macOS / Windows 标签页，本材料只保留 Linux 版〕

```console
$ source /opt/ros/jazzy/setup.bash
```

> 〔C1 说明〕

[18] Consult the installation guide you followed if these commands don't work for you.

> [18] 〔译〕

#### 1.3.2 Create a new directory

[19] Best practice is to create a new directory for every new workspace. The name doesn't matter, but it is helpful to have it indicate the purpose of the workspace. Let's choose the directory name `ros2_ws`, for "development workspace":

> [19] 〔译〕

> 〔原文此处有 Linux / macOS / Windows 标签页，本材料只保留 Linux 版〕

```console
$ mkdir -p ~/ros2_ws/src
$ cd ~/ros2_ws/src
```

> 〔C2 说明〕

[20] Another best practice is to put any packages in your workspace into the `src` directory. The above code creates a `src` directory inside `ros2_ws` and then navigates into it.

> [20] 〔译〕

#### 1.3.3 Clone a sample repo

[21] Ensure you're still in the `ros2_ws/src` directory before you clone.

> [21] 〔译〕

[22] In the rest of the beginner developer tutorials, you will create your own packages, but for now you will practice putting a workspace together using existing packages.

> [22] 〔译〕

[23] If you went through the Beginner: CLI Tools tutorials, you'll be familiar with `turtlesim`, one of the packages in ros_tutorials（https://github.com/ros/ros_tutorials/）.

> [23] 〔译〕

[24] A repo can have multiple branches. You need to check out the one that targets your installed ROS 2 distro. When you clone this repo, add the `-b` argument followed by that branch.

> [24] 〔译〕

[25] In the `ros2_ws/src` directory, run the following command:

> [25] 〔译〕

```console
$ git clone https://github.com/ros/ros_tutorials.git -b jazzy
```

> 〔C3 说明〕

[26] Now `ros_tutorials` is cloned in your workspace. The `ros_tutorials` repository contains the `turtlesim` package, which we'll use in the rest of this tutorial. The other packages in this repository are not built because they contain a `COLCON_IGNORE` file.

> [26] 〔译〕

[27] So far you have populated your workspace with a sample package, but it isn't a fully-functional workspace yet. You need to resolve the dependencies first and then build the workspace.

> [27] 〔译〕

#### 1.3.4 Resolve dependencies

[28] Before building the workspace, you need to resolve the package dependencies. You may have all the dependencies already, but best practice is to check for dependencies every time you clone. You wouldn't want a build to fail after a long wait only to realize that you have missing dependencies.

> [28] 〔译〕

[29] From the root of your workspace (`ros2_ws`), run the following command:

> [29] 〔译〕

> 〔原文此处有 Linux / macOS / Windows 标签页，本材料只保留 Linux 版〕

[30] If you're still in the `src` directory with the `ros_tutorials` clone, make sure to run `cd ..` to move back up to the workspace (`ros2_ws`).

> [30] 〔译〕

```console
$ cd ..
$ rosdep install -i --from-path src --rosdistro jazzy -y
```

> 〔C4 说明〕

[31] If you installed ROS 2 on Linux from source or the binary archive, you will need to use the rosdep command from their installation instructions. Here are the from-source rosdep section and the binary archive rosdep section.

> [31] 〔译〕

[32] If you already have all your dependencies, the console will return:

> [32] 〔译〕

```text
#All required rosdeps installed successfully
```

> 〔C5 说明〕

[33] Packages declare their dependencies in the package.xml file (you will learn more about packages in the next tutorial). This command walks through those declarations and installs the ones that are missing. You can learn more about `rosdep` in another tutorial (coming soon).

> [33] 〔译〕

#### 1.3.5 Build the workspace with colcon

[34] From the root of your workspace (`ros2_ws`), you can now build your packages using the command:

> [34] 〔译〕

> 〔原文此处有 Linux / macOS / Windows 标签页，本材料只保留 Linux 版〕

```console
$ colcon build
Starting >>> turtlesim
Finished <<< turtlesim [5.49s]

Summary: 1 package finished [5.58s]
```

> 〔C6 说明〕

**Note**

[35] Other useful arguments for `colcon build`:

> [35] 〔译〕

[36] * `--packages-up-to` builds the package you want, plus all its dependencies, but not the whole workspace (saves time)

> [36] 〔译〕

[37] * `--symlink-install` saves you from having to rebuild every time you tweak python scripts

> [37] 〔译〕

[38] * `--event-handlers console_direct+` shows console output while building (can otherwise be found in the `log` directory)

> [38] 〔译〕

[39] * `--executor sequential` processes the packages one by one instead of using parallelism

> [39] 〔译〕

[40] Once the build is finished, enter the command in the workspace root (`~/ros2_ws`). You will see that colcon has created new directories:

> [40] 〔译〕

> 〔原文此处有 Linux / macOS / Windows 标签页，本材料只保留 Linux 版〕

```console
$ ls
build  install  log  src
```

> 〔C7 说明〕

[41] The `install` directory is where your workspace's setup files are, which you can use to source your overlay.

> [41] 〔译〕

#### 1.3.6 Source the overlay

[42] Before sourcing the overlay, it is very important that you open a new terminal, separate from the one where you built the workspace. Sourcing an overlay in the same terminal where you built, or likewise building where an overlay is sourced, may create complex issues.

> [42] 〔译〕

[43] In the new terminal, source your main ROS 2 environment as the "underlay", so you can build the overlay "on top of" it:

> [43] 〔译〕

> 〔原文此处有 Linux / macOS / Windows 标签页，本材料只保留 Linux 版〕

```console
$ source /opt/ros/jazzy/setup.bash
```

> 〔C8 说明〕

[44] Go into the root of your workspace:

> [44] 〔译〕

> 〔原文此处有 Linux / macOS / Windows 标签页，本材料只保留 Linux 版〕

```console
$ cd ~/ros2_ws
```

> 〔C9 说明〕

[45] In the root, source your overlay:

> [45] 〔译〕

> 〔原文此处有 Linux / macOS / Windows 标签页，本材料只保留 Linux 版〕

```console
$ source install/local_setup.bash
```

> 〔C10 说明〕

**Note**

[46] Sourcing the `local_setup` of the overlay will only add the packages available in the overlay to your environment. `setup` sources the overlay as well as the underlay it was created in, allowing you to utilize both workspaces.

> [46] 〔译〕

[47] So, sourcing your main ROS 2 installation's `setup` and then the `ros2_ws` overlay's `local_setup`, like you just did, is the same as just sourcing `ros2_ws`'s `setup`, because that includes the environment of its underlay.

> [47] 〔译〕

[48] Now you can run the `turtlesim` package from the overlay:

> [48] 〔译〕

```console
$ ros2 run turtlesim turtlesim_node
```

> 〔C11 说明〕

[49] But how can you tell that this is the overlay turtlesim running, and not your main installation's turtlesim?

> [49] 〔译〕

[50] Let's modify turtlesim in the overlay so you can see the effects:

> [50] 〔译〕

[51] * You can modify and rebuild packages in the overlay separately from the underlay.

> [51] 〔译〕

[52] * The overlay takes precedence over the underlay.

> [52] 〔译〕

#### 1.3.7 Modify the overlay

[53] You can modify `turtlesim` in your overlay by editing the title bar on the turtlesim window. To do this, locate the `turtle_frame.cpp` file in `~/ros2_ws/src/ros_tutorials/turtlesim/src`. Open `turtle_frame.cpp` with your preferred text editor.

> [53] 〔译〕

[54] Find the function `setWindowTitle("TurtleSim");`, change the value `"TurtleSim"` to `"MyTurtleSim"`, and save the file.

> [54] 〔译〕

[55] Return to the first terminal where you ran `colcon build` earlier and run it again.

> [55] 〔译〕

[56] Return to the second terminal (where the overlay is sourced) and run turtlesim again:

> [56] 〔译〕

```console
$ ros2 run turtlesim turtlesim_node
```

> 〔C12 说明〕

[57] You will see the title bar on the turtlesim window now says "MyTurtleSim".

> [57] 〔译〕

> 〔原文此处有图：images/overlay.png〕

[58] Even though your main ROS 2 environment was sourced in this terminal earlier, the overlay of your `ros2_ws` environment takes precedence over the contents of the underlay.

> [58] 〔译〕

[59] To see that your underlay is still intact, open a brand new terminal and source only your ROS 2 installation. Run turtlesim again:

> [59] 〔译〕

```console
$ ros2 run turtlesim turtlesim_node
```

> 〔C13 说明〕

> 〔原文此处有图：images/underlay.png〕

[60] You can see that modifications in the overlay did not actually affect anything in the underlay.

> [60] 〔译〕

### 1.4 Summary

[61] In this tutorial, you sourced your main ROS 2 distro install as your underlay, and created an overlay by cloning and building packages in a new workspace. The overlay gets prepended to the path, and takes precedence over the underlay, as you saw with your modified turtlesim.

> [61] 〔译〕

[62] Using overlays is recommended for working on a small number of packages, so you don't have to put everything in the same workspace and rebuild a huge workspace on every iteration.

> [62] 〔译〕

### 1.5 Next steps

[63] Now that you understand the details behind creating, building and sourcing your own workspace, you can learn how to create your own packages.

> [63] 〔译〕


## 2. Creating your first ROS 2 package

> 原文：https://docs.ros.org/en/jazzy/Tutorials/Beginner-Client-Libraries/Creating-Your-First-ROS2-Package.html

[1] **Goal:** Create a new package using either CMake or Python, and run its executable.

> [1] 〔译〕

[2] **Tutorial level:** Beginner

> [2] 〔译〕

[3] **Time:** 15 minutes

> [3] 〔译〕

### 2.1 Background

#### 2.1.1 What is a ROS 2 package?

[4] A package is an organizational unit for your ROS 2 code. If you want to be able to install your code or share it with others, then you'll need it organized in a package. With packages, you can release your ROS 2 work and allow others to build and use it easily.

> [4] 〔译〕

[5] Package creation in ROS 2 uses ament as its build system and colcon as its build tool. You can create a package using either CMake or Python, which are officially supported, though other build types do exist.

> [5] 〔译〕

#### 2.1.2 What makes up a ROS 2 package?

[6] ROS 2 Python and CMake packages each have their own minimum required contents:

> [6] 〔译〕

> 〔原文此处有 CMake / Python 标签页，本材料只保留 Python 版〕

[7] * `package.xml` file containing meta information about the package

> [7] 〔译〕

[8] * `resource/` marker file for the package

> [8] 〔译〕

[9] * `setup.cfg` is required when a package has executables, so `ros2 run` can find them

> [9] 〔译〕

[10] * `setup.py` containing instructions for how to install the package

> [10] 〔译〕

[11] * `package_name` - a directory with the same name as your package, used by ROS 2 tools to find your package, contains `__init__.py`

> [11] 〔译〕

[12] The simplest possible package may have a file structure that looks like:

> [12] 〔译〕

> 〔原文此处有 CMake / Python 标签页，本材料只保留 Python 版〕

```console
my_package/
      package.xml
      resource/my_package
      setup.cfg
      setup.py
      my_package/
```

> 〔C1 说明〕

#### 2.1.3 Packages in a workspace

[13] A single workspace can contain as many packages as you want, each in their own folder. You can also have packages of different build types in one workspace (CMake, Python, etc.). You cannot have nested packages.

> [13] 〔译〕

[14] Best practice is to have a `src` folder within your workspace, and to create your packages in there. This keeps the top level of the workspace "clean".

> [14] 〔译〕

[15] A trivial workspace might look like:

> [15] 〔译〕

```console
workspace_folder/
    src/
      cpp_package_1/
          CMakeLists.txt
          include/cpp_package_1/
          package.xml
          src/

      py_package_1/
          package.xml
          resource/py_package_1
          setup.cfg
          setup.py
          py_package_1/
      ...
      cpp_package_n/
          CMakeLists.txt
          include/cpp_package_n/
          package.xml
          src/
```

> 〔C2 说明〕

### 2.2 Prerequisites

[16] You should have a ROS 2 workspace after following the instructions in the previous tutorial. You will create your package in this workspace.

> [16] 〔译〕

### 2.3 Tasks

#### 2.3.1 Create a package

[17] First, source your ROS 2 installation.

> [17] 〔译〕

[18] Let's use the workspace you created in the previous tutorial, `ros2_ws`, for your new package.

> [18] 〔译〕

[19] Make sure you are in the `src` folder before running the package creation command.

> [19] 〔译〕

> 〔原文此处有 Linux / macOS / Windows 标签页，本材料只保留 Linux 版〕

```console
$ cd ~/ros2_ws/src
```

> 〔C3 说明〕

[20] The command syntax for creating a new package in ROS 2 is:

> [20] 〔译〕

> 〔原文此处有 CMake / Python 标签页，本材料只保留 Python 版〕

```console
$ ros2 pkg create --build-type ament_python --license Apache-2.0 <package_name>
```

> 〔C4 说明〕

[21] For this tutorial, you will use the optional arguments `--node-name` and `--license`. `--node-name` option creates a simple Hello World type executable in the package, and `--license` declares the license information for the package.

> [21] 〔译〕

[22] Enter the following command in your terminal:

> [22] 〔译〕

> 〔原文此处有 CMake / Python 标签页，本材料只保留 Python 版〕

```console
$ ros2 pkg create --build-type ament_python --license Apache-2.0 --node-name my_node my_package
```

> 〔C5 说明〕

[23] You will now have a new folder within your workspace's `src` directory called `my_package`.

> [23] 〔译〕

[24] After running the command, your terminal will return the message:

> [24] 〔译〕

> 〔原文此处有 CMake / Python 标签页，本材料只保留 Python 版〕

```console
going to create a new package
package name: my_package
destination directory: /home/user/ros2_ws/src
package format: 3
version: 0.0.0
description: TODO: Package description
maintainer: ['<name> <email>']
licenses: ['Apache-2.0']
build type: ament_python
dependencies: []
node_name: my_node
creating folder ./my_package
creating ./my_package/package.xml
creating source folder
creating folder ./my_package/my_package
creating ./my_package/setup.py
creating ./my_package/setup.cfg
creating folder ./my_package/resource
creating ./my_package/resource/my_package
creating ./my_package/my_package/__init__.py
creating folder ./my_package/test
creating ./my_package/test/test_copyright.py
creating ./my_package/test/test_flake8.py
creating ./my_package/test/test_pep257.py
creating ./my_package/my_package/my_node.py
```

> 〔C6 说明〕

[25] You can see the automatically generated files for the new package.

> [25] 〔译〕

#### 2.3.2 Build a package

[26] Putting packages in a workspace is especially valuable because you can build many packages at once by running `colcon build` in the workspace root. Otherwise, you would have to build each package individually.

> [26] 〔译〕

[27] Return to the root of your workspace:

> [27] 〔译〕

> 〔原文此处有 Linux / macOS / Windows 标签页，本材料只保留 Linux 版〕

```console
$ cd ~/ros2_ws
```

> 〔C7 说明〕

[28] Now you can build your packages:

> [28] 〔译〕

> 〔原文此处有 Linux / macOS / Windows 标签页，本材料只保留 Linux 版〕

```console
$ colcon build
```

> 〔C8 说明〕

[29] Recall from the last tutorial that you also have the `ros_tutorials` packages in your `ros2_ws`. You might have noticed that running `colcon build` also built the `turtlesim` package. That's fine when you only have a few packages in your workspace, but when there are many packages, `colcon build` can take a long time.

> [29] 〔译〕

[30] To build only the `my_package` package next time, you can run:

> [30] 〔译〕

```console
$ colcon build --packages-select my_package
```

> 〔C9 说明〕

#### 2.3.3 Source the setup file

[31] To use your new package and executable, first open a new terminal and source your main ROS 2 installation.

> [31] 〔译〕

[32] Then, from inside the `ros2_ws` directory, run the following command to source your workspace:

> [32] 〔译〕

> 〔原文此处有 Linux / macOS / Windows 标签页，本材料只保留 Linux 版〕

```console
$ source install/local_setup.bash
```

> 〔C10 说明〕

[33] Now that your workspace has been added to your path, you will be able to use your new package's executables.

> [33] 〔译〕

#### 2.3.4 Use the package

[34] To run the executable you created using the `--node-name` argument during package creation, enter the command:

> [34] 〔译〕

```console
$ ros2 run my_package my_node
```

> 〔C11 说明〕

[35] Which will return a message to your terminal:

> [35] 〔译〕

> 〔原文此处有 CMake / Python 标签页，本材料只保留 Python 版〕

```console
Hi from my_package.
```

> 〔C12 说明〕

#### 2.3.5 Examine package contents

[36] Inside `ros2_ws/src/my_package`, you will see the files and folders that `ros2 pkg create` automatically generated:

> [36] 〔译〕

> 〔原文此处有 CMake / Python 标签页，本材料只保留 Python 版〕

```console
my_package  package.xml  resource  setup.cfg  setup.py  test
```

> 〔C13 说明〕

[37] `my_node.py` is inside the `my_package` directory. This is where all your custom Python nodes will go in the future.

> [37] 〔译〕

#### 2.3.6 Customize package.xml

[38] You may have noticed in the return message after creating your package that the fields `description` and `license` contain `TODO` notes. That's because the package description and license declaration are not automatically set, but are required if you ever want to release your package. The `maintainer` field may also need to be filled in.

> [38] 〔译〕

[39] From `ros2_ws/src/my_package`, open `package.xml` using your preferred text editor:

> [39] 〔译〕

> 〔原文此处有 CMake / Python 标签页，本材料只保留 Python 版〕

```xml
<?xml version="1.0"?>
<?xml-model
   href="http://download.ros.org/schema/package_format3.xsd"
   schematypens="http://www.w3.org/2001/XMLSchema"?>
<package format="3">
 <name>my_package</name>
 <version>0.0.0</version>
 <description>TODO: Package description</description>
 <maintainer email="user@todo.todo">user</maintainer>
 <license>TODO: License declaration</license>

 <test_depend>ament_copyright</test_depend>
 <test_depend>ament_flake8</test_depend>
 <test_depend>ament_pep257</test_depend>
 <test_depend>python3-pytest</test_depend>

 <export>
   <build_type>ament_python</build_type>
 </export>
</package>
```

> 〔C14 说明〕

[40] Input your name and email on the `maintainer` line if it hasn't been automatically populated for you. Then, edit the `description` line to summarize the package:

> [40] 〔译〕

```xml
<description>Beginner client libraries tutorials practice package</description>
```

> 〔C15 说明〕

[41] Then, update the `license` line. You can read more about open source licenses here（https://opensource.org/licenses/alphabetical）. Since this package is only for practice, it's safe to use any license. We'll use `Apache-2.0`:

> [41] 〔译〕

```xml
<license>Apache-2.0</license>
```

> 〔C16 说明〕

[42] Don't forget to save once you're done editing.

> [42] 〔译〕

[43] Below the license tag, you will see some tag names ending with `_depend`. This is where your `package.xml` would list its dependencies on other packages, for colcon to search for. `my_package` is simple and doesn't have any dependencies, but you will see this space being utilized in upcoming tutorials.

> [43] 〔译〕

> 〔原文此处有 CMake / Python 标签页，本材料只保留 Python 版〕

[44] The `setup.py` file contains the same description, maintainer and license fields as `package.xml`, so you need to set those as well. They need to match exactly in both files. The version and name (`package_name`) also need to match exactly, and should be automatically populated in both files.

> [44] 〔译〕

[45] Open `setup.py` with your preferred text editor.

> [45] 〔译〕

```python
from setuptools import find_packages, setup

package_name = 'my_py_pkg'

setup(
 name=package_name,
 version='0.0.0',
 packages=find_packages(exclude=['test']),
 data_files=[
     ('share/ament_index/resource_index/packages',
             ['resource/' + package_name]),
     ('share/' + package_name, ['package.xml']),
   ],
 install_requires=['setuptools'],
 zip_safe=True,
 maintainer='TODO',
 maintainer_email='TODO',
 description='TODO: Package description',
 license='TODO: License declaration',
 tests_require=['pytest'],
 entry_points={
     'console_scripts': [
             'my_node = my_py_pkg.my_node:main'
     ],
   },
)
```

> 〔C17 说明〕

[46] Edit the `maintainer`, `maintainer_email`, and `description` lines to match `package.xml`.

> [46] 〔译〕

[47] Don't forget to save the file.

> [47] 〔译〕

### 2.4 Summary

[48] You've created a package to organize your code and make it easy to use for others.

> [48] 〔译〕

[49] Your package was automatically populated with the necessary files, and then you used colcon to build it so you can use its executables in your local environment.

> [49] 〔译〕

### 2.5 Next steps

[50] Next, let's add something meaningful to a package. You'll start with a simple publisher/subscriber system, which you can choose to write in either C++ or Python.

> [50] 〔译〕


## 3. Using parameters in a class (Python)

> 原文：https://docs.ros.org/en/jazzy/Tutorials/Beginner-Client-Libraries/Using-Parameters-In-A-Class-Python.html

[1] **Goal:** Create and run a class with ROS parameters using Python.

> [1] 〔译〕

[2] **Tutorial level:** Beginner

> [2] 〔译〕

[3] **Time:** 20 minutes

> [3] 〔译〕

### 3.1 Background

[4] When making your own nodes you will sometimes need to add parameters that can be set from the launch file.

> [4] 〔译〕

[5] This tutorial will show you how to create those parameters in a Python class, and how to set them in a launch file.

> [5] 〔译〕

### 3.2 Prerequisites

[6] In previous tutorials, you learned how to create a workspace and create a package. You have also learned about parameters and their function in a ROS 2 system.

> [6] 〔译〕

### 3.3 Tasks

#### 3.3.1 Create a package

[7] Open a new terminal and source your ROS 2 installation so that `ros2` commands will work.

> [7] 〔译〕

[8] Follow these instructions to create a new workspace named `ros2_ws`.

> [8] 〔译〕

[9] Recall that packages should be created in the `src` directory, not the root of the workspace. Navigate into `ros2_ws/src` and create a new package:

> [9] 〔译〕

```console
$ ros2 pkg create --build-type ament_python --license Apache-2.0 python_parameters --dependencies rclpy
```

> 〔C1 说明〕

[10] Your terminal will return a message verifying the creation of your package `python_parameters` and all its necessary files and folders.

> [10] 〔译〕

[11] The `--dependencies` argument will automatically add the necessary dependency lines to `package.xml`.

> [11] 〔译〕

##### 3.3.1.1 Update `package.xml`

[12] Because you used the `--dependencies` option during package creation, you don't have to manually add dependencies to `package.xml`.

> [12] 〔译〕

[13] As always, though, make sure to add the description, maintainer email and name, and license information to `package.xml`.

> [13] 〔译〕

```xml
<description>Python parameter tutorial</description>
<maintainer email="you@email.com">Your Name</maintainer>
<license>Apache-2.0</license>
```

> 〔C2 说明〕

#### 3.3.2 Write the Python node

[14] Inside the `ros2_ws/src/python_parameters/python_parameters` directory, create a new file called `python_parameters_node.py` and paste the following code within:

> [14] 〔译〕

```python
import rclpy
from rclpy.node import Node

class MinimalParam(Node):
    def __init__(self):
        super().__init__('minimal_param_node')

        self.declare_parameter('my_parameter', 'world')

        self.timer = self.create_timer(1, self.timer_callback)

    def timer_callback(self):
        my_param = self.get_parameter('my_parameter').get_parameter_value().string_value

        self.get_logger().info('Hello %s!' % my_param)

        my_new_param = rclpy.parameter.Parameter(
            'my_parameter',
            rclpy.Parameter.Type.STRING,
            'world'
        )
        all_new_parameters = [my_new_param]
        self.set_parameters(all_new_parameters)

def main():
    rclpy.init()
    node = MinimalParam()
    rclpy.spin(node)

if __name__ == '__main__':
    main()
```

> 〔C3 说明〕

##### 3.3.2.1 Examine the code

[15] The `import` statements at the top are used to import the package dependencies.

> [15] 〔译〕

[16] The next piece of code creates the class and the constructor. The line `self.declare_parameter('my_parameter', 'world')` of the constructor creates a parameter with the name `my_parameter` and a default value of `world`. The parameter type is inferred from the default value, so in this case it would be set to a string type.

> [16] 〔译〕

[17] Next the `timer` is initialized with a period of 1, which causes the `timer_callback` function to be executed once a second.

> [17] 〔译〕

```python
class MinimalParam(Node):
    def __init__(self):
        super().__init__('minimal_param_node')

        self.declare_parameter('my_parameter', 'world')

        self.timer = self.create_timer(1, self.timer_callback)
```

> 〔C4 说明〕

[18] The first line of our `timer_callback` function gets the parameter `my_parameter` from the node, and stores it in `my_param`. Next the `get_logger` function ensures the event is logged. The `set_parameters` function then sets the parameter `my_parameter` back to the default string value `world`.

> [18] 〔译〕

[19] In the case that the user changed the parameter externally, this ensures it is always reset back to the original.

> [19] 〔译〕

```python
def timer_callback(self):
    my_param = self.get_parameter('my_parameter').get_parameter_value().string_value

    self.get_logger().info('Hello %s!' % my_param)

    my_new_param = rclpy.parameter.Parameter(
        'my_parameter',
        rclpy.Parameter.Type.STRING,
        'world'
    )
    all_new_parameters = [my_new_param]
    self.set_parameters(all_new_parameters)
```

> 〔C5 说明〕

[20] Following the `timer_callback` is our `main`. Here ROS 2 is initialized, an instance of the `MinimalParam` class is constructed, and `rclpy.spin` starts processing data from the node.

> [20] 〔译〕

```python
def main():
    rclpy.init()
    node = MinimalParam()
    rclpy.spin(node)

if __name__ == '__main__':
    main()
```

> 〔C6 说明〕

###### 3.3.2.1.1 (Optional) Add ParameterDescriptor

[21] Optionally, you can set a descriptor for the parameter. Descriptors allow you to specify a text description of the parameter and its constraints, like making it read-only, specifying a range, etc. For that to work, the `__init__` code has to be changed to:

> [21] 〔译〕

```python
# ...

class MinimalParam(Node):
    def __init__(self):
        super().__init__('minimal_param_node')

        from rcl_interfaces.msg import ParameterDescriptor
        my_parameter_descriptor = ParameterDescriptor(description='This parameter is mine!')

        self.declare_parameter('my_parameter', 'world', my_parameter_descriptor)

        self.timer = self.create_timer(1, self.timer_callback)
```

> 〔C7 说明〕

[22] Since we are importing `rcl_interfaces`, we need to add the dependency to `package.xml` to avoid any dependency issue in the future:

> [22] 〔译〕

```xml
# ...
<depend>rclpy</depend>
<depend>rcl_interfaces</depend>
```

> 〔C8 说明〕

[23] The rest of the code remains the same. Once you run the node, you can then run `ros2 param describe /minimal_param_node my_parameter` to see the type and description.

> [23] 〔译〕

##### 3.3.2.2 Add an entry point

[24] Open the `setup.py` file. Again, match the `maintainer`, `maintainer_email`, `description` and `license` fields to your `package.xml`:

> [24] 〔译〕

```python
maintainer='YourName',
maintainer_email='you@email.com',
description='Python parameter tutorial',
license='Apache-2.0',
```

> 〔C9 说明〕

[25] Add the following line within the `console_scripts` brackets of the `entry_points` field:

> [25] 〔译〕

```python
entry_points={
    'console_scripts': [
        'minimal_param_node = python_parameters.python_parameters_node:main',
    ],
},
```

> 〔C10 说明〕

[26] Don't forget to save.

> [26] 〔译〕

#### 3.3.3 Build and run

[27] It's good practice to run `rosdep` in the root of your workspace (`ros2_ws`) to check for missing dependencies before building:

> [27] 〔译〕

> 〔原文此处有 Linux / macOS / Windows 标签页，本材料只保留 Linux 版〕

```console
$ rosdep install -i --from-path src --rosdistro jazzy -y
```

> 〔C11 说明〕

[28] Navigate back to the root of your workspace, `ros2_ws`, and build your new package:

> [28] 〔译〕

> 〔原文此处有 Linux / macOS / Windows 标签页，本材料只保留 Linux 版〕

```console
$ colcon build --packages-select python_parameters
```

> 〔C12 说明〕

[29] Open a new terminal, navigate to `ros2_ws`, and source the setup files:

> [29] 〔译〕

> 〔原文此处有 Linux / macOS / Windows 标签页，本材料只保留 Linux 版〕

```console
$ source install/setup.bash
```

> 〔C13 说明〕

[30] Now run the node. The terminal should return `Hello world!` every second:

> [30] 〔译〕

```console
$ ros2 run python_parameters minimal_param_node
[INFO] [parameter_node]: Hello world!
```

> 〔C14 说明〕

[31] Now you can see the default value of your parameter, but you want to be able to set it yourself. There are two ways to accomplish this.

> [31] 〔译〕

##### 3.3.3.1 Change via the console

[32] This part will use the knowledge you have gained from the tutorial about parameters and apply it to the node you have just created.

> [32] 〔译〕

[33] Make sure the node is running:

> [33] 〔译〕

```console
$ ros2 run python_parameters minimal_param_node
```

> 〔C15 说明〕

[34] Open another terminal, source the setup files from inside `ros2_ws` again, and enter the following line:

> [34] 〔译〕

```console
$ ros2 param list
```

> 〔C16 说明〕

[35] There you will see the custom parameter `my_parameter`. To change it, simply run the following line in the console:

> [35] 〔译〕

```console
$ ros2 param set /minimal_param_node my_parameter earth
```

> 〔C17 说明〕

[36] You know it went well if you get the output `Set parameter successful`. If you look at the other terminal, you should see the output change to `[INFO] [minimal_param_node]: Hello earth!`

> [36] 〔译〕

[37] Since the node afterwards set the parameter back to `world`, further outputs show `[INFO] [minimal_param_node]: Hello world!`

> [37] 〔译〕

##### 3.3.3.2 Change via a launch file

[38] You can also set parameters in a launch file, but first you will need to add a launch directory. Inside the `ros2_ws/src/python_parameters/` directory, create a new directory called `launch`. In there, create a new file called `python_parameters_launch.py`

> [38] 〔译〕

```python
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(
            package='python_parameters',
            executable='minimal_param_node',
            name='custom_minimal_param_node',
            output='screen',
            emulate_tty=True,
            parameters=[
                {'my_parameter': 'earth'}
            ]
        )
    ])
```

> 〔C18 说明〕

[39] Here you can see that we set `my_parameter` to `earth` when we launch our node `parameter_node`. By adding the two lines below, we ensure our output is printed in our console.

> [39] 〔译〕

```console
output="screen",
emulate_tty=True,
```

> 〔C19 说明〕

[40] Now open the `setup.py` file. Add the `import` statements to the top of the file, and the other new statement to the `data_files` parameter to include all launch files:

> [40] 〔译〕

```python
import os
from glob import glob
# ...

setup(
  # ...
  data_files=[
      # ...
      (os.path.join('share', package_name, 'launch'), glob('launch/*')),
    ]
  )
```

> 〔C20 说明〕

[41] Open a console and navigate to the root of your workspace, `ros2_ws`, and build your new package:

> [41] 〔译〕

> 〔原文此处有 Linux / macOS / Windows 标签页，本材料只保留 Linux 版〕

```console
$ colcon build --packages-select python_parameters
```

> 〔C21 说明〕

[42] Then source the setup files in a new terminal:

> [42] 〔译〕

> 〔原文此处有 Linux / macOS / Windows 标签页，本材料只保留 Linux 版〕

```console
$ source install/setup.bash
```

> 〔C22 说明〕

[43] Now run the node using the launch file we have just created:

> [43] 〔译〕

```console
$ ros2 launch python_parameters python_parameters_launch.py
[INFO] [custom_minimal_param_node]: Hello earth!
```

> 〔C23 说明〕

[44] Further outputs should show `[INFO] [minimal_param_node]: Hello world!` every second.

> [44] 〔译〕

### 3.4 Summary

[45] You created a node with a custom parameter that can be set either from a launch file or the command line. You added the dependencies, executables, and a launch file to the package configuration files so that you could build and run them, and see the parameter in action.

> [45] 〔译〕

### 3.5 Next steps

[46] Now that you have some packages and ROS 2 systems of your own, the next tutorial will show you how to examine issues in your environment and systems in case you have problems.

> [46] 〔译〕


## 4. Understanding ROS 2 parameters

> 原文：https://docs.ros.org/en/jazzy/Tutorials/Beginner-CLI-Tools/Understanding-ROS2-Parameters/Understanding-ROS2-Parameters.html

[1] **Goal:** Learn how to get, set, save and reload parameters in ROS 2.

> [1] 〔译〕

[2] **Tutorial level:** Beginner

> [2] 〔译〕

[3] **Time:** 5 minutes

> [3] 〔译〕

### 4.1 Background

[4] A parameter is a configuration value of a node. You can think of parameters as node settings. A node can store parameters as integers, floats, booleans, strings, and lists.

> [4] 〔译〕

[5] In ROS 2, each node maintains its own parameters. For more background on parameters, please see the concept document.

> [5] 〔译〕

### 4.2 Prerequisites

[6] This tutorial uses the turtlesim package.

> [6] 〔译〕

[7] As always, don't forget to source ROS 2 in every new terminal you open.

> [7] 〔译〕

### 4.3 Tasks

#### 4.3.1 Setup

[8] Start up the two turtlesim nodes, `/turtlesim` and `/teleop_turtle`.

> [8] 〔译〕

[9] Open a new terminal and run:

> [9] 〔译〕

```console
$ ros2 run turtlesim turtlesim_node
```

> 〔C1 说明〕

[10] Open another terminal and run:

> [10] 〔译〕

```console
$ ros2 run turtlesim turtle_teleop_key
```

> 〔C2 说明〕

#### 4.3.2 ros2 param list

[11] To see the parameters belonging to your nodes, open a new terminal and enter the command:

> [11] 〔译〕

```console
$ ros2 param list
/teleop_turtle:
  qos_overrides./parameter_events.publisher.depth
  qos_overrides./parameter_events.publisher.durability
  qos_overrides./parameter_events.publisher.history
  qos_overrides./parameter_events.publisher.reliability
  scale_angular
  scale_linear
  use_sim_time
/turtlesim:
  background_b
  background_g
  background_r
  qos_overrides./parameter_events.publisher.depth
  qos_overrides./parameter_events.publisher.durability
  qos_overrides./parameter_events.publisher.history
  qos_overrides./parameter_events.publisher.reliability
  use_sim_time
```

> 〔C3 说明〕

[12] You see the node namespaces, `/teleop_turtle` and `/turtlesim`, followed by each node's parameters.

> [12] 〔译〕

[13] Every node has the parameter `use_sim_time`; it's not unique to turtlesim.

> [13] 〔译〕

[14] Based on their names, it looks like `/turtlesim`'s parameters determine the background color of the turtlesim window using RGB color values.

> [14] 〔译〕

[15] To determine a parameter's type, you can use `ros2 param get`.

> [15] 〔译〕

#### 4.3.3 ros2 param get

[16] To display the type and current value of a parameter, use the command:

> [16] 〔译〕

```console
$ ros2 param get <node_name> <parameter_name>
```

> 〔C4 说明〕

[17] Let's find out the current value of `/turtlesim`'s parameter `background_g`:

> [17] 〔译〕

```console
$ ros2 param get /turtlesim background_g
Integer value is: 86
```

> 〔C5 说明〕

[18] Now you know `background_g` holds an integer value.

> [18] 〔译〕

[19] If you run the same command on `background_r` and `background_b`, you will get the values `69` and `255`, respectively.

> [19] 〔译〕

#### 4.3.4 ros2 param set

[20] To change a parameter's value at runtime, use the command:

> [20] 〔译〕

```console
$ ros2 param set <node_name> <parameter_name> <value>
```

> 〔C6 说明〕

[21] Let's change `/turtlesim`'s background color:

> [21] 〔译〕

```console
$ ros2 param set /turtlesim background_r 150
Set parameter successful
```

> 〔C7 说明〕

[22] The background of your turtlesim window should change colors:

> [22] 〔译〕

> 〔原文此处有图：images/set.png〕

[23] Setting parameters with the `set` command will only change them in your current session, not permanently. However, you can save your settings and reload them the next time you start a node.

> [23] 〔译〕

#### 4.3.5 ros2 param dump

[24] You can view all of a node's current parameter values by using the command:

> [24] 〔译〕

```console
$ ros2 param dump <node_name>
```

> 〔C8 说明〕

[25] The command prints to the standard output (stdout) by default but you can also redirect the parameter values into a file to save them for later. To save your current configuration of `/turtlesim`'s parameters into the file `turtlesim.yaml`, enter the command:

> [25] 〔译〕

```console
$ ros2 param dump /turtlesim > turtlesim.yaml
```

> 〔C9 说明〕

[26] You will find a new file in the current working directory your shell is running in. If you open this file, you'll see the following content:

> [26] 〔译〕

```yaml
/turtlesim:
  ros__parameters:
    background_b: 255
    background_g: 86
    background_r: 150
    qos_overrides:
      /parameter_events:
        publisher:
          depth: 1000
          durability: volatile
          history: keep_last
          reliability: reliable
    use_sim_time: false
```

> 〔C10 说明〕

[27] Dumping parameters comes in handy if you want to reload the node with the same parameters in the future.

> [27] 〔译〕

#### 4.3.6 ros2 param load

[28] You can load parameters from a file to a currently running node using the command:

> [28] 〔译〕

```console
$ ros2 param load <node_name> <parameter_file>
```

> 〔C11 说明〕

[29] To load the `turtlesim.yaml` file generated with `ros2 param dump` into `/turtlesim` node's parameters, enter the command:

> [29] 〔译〕

```console
$ ros2 param load /turtlesim turtlesim.yaml
Set parameter background_b successful
Set parameter background_g successful
Set parameter background_r successful
Set parameter qos_overrides./parameter_events.publisher.depth failed: parameter 'qos_overrides./parameter_events.publisher.depth' cannot be set because it is read-only
Set parameter qos_overrides./parameter_events.publisher.durability failed: parameter 'qos_overrides./parameter_events.publisher.durability' cannot be set because it is read-only
Set parameter qos_overrides./parameter_events.publisher.history failed: parameter 'qos_overrides./parameter_events.publisher.history' cannot be set because it is read-only
Set parameter qos_overrides./parameter_events.publisher.reliability failed: parameter 'qos_overrides./parameter_events.publisher.reliability' cannot be set because it is read-only
Set parameter use_sim_time successful
```

> 〔C12 说明〕

**Note**

[30] Read-only parameters can only be modified at startup and not afterwards, that is why there are some warnings for the "qos_overrides" parameters.

> [30] 〔译〕

#### 4.3.7 Load parameter file on node startup

[31] To start the same node using your saved parameter values, use:

> [31] 〔译〕

```console
$ ros2 run <package_name> <executable_name> --ros-args --params-file <file_name>
```

> 〔C13 说明〕

[32] This is the same command you always use to start turtlesim, with the added flags `--ros-args` and `--params-file`, followed by the file you want to load.

> [32] 〔译〕

[33] Stop your running turtlesim node, and try reloading it with your saved parameters, using:

> [33] 〔译〕

```console
$ ros2 run turtlesim turtlesim_node --ros-args --params-file turtlesim.yaml
```

> 〔C14 说明〕

[34] The turtlesim window should appear as usual, but with the purple background you set earlier.

> [34] 〔译〕

**Note**

[35] When a parameter file is used at node startup, all parameters, including the read-only ones, will be updated.

> [35] 〔译〕

### 4.4 Summary

[36] Nodes have parameters to define their default configuration values. You can `get` and `set` parameter values from the command line. You can also save the parameter settings to a file to reload them in a future session.

> [36] 〔译〕

### 4.5 Next steps

[37] Jumping back to ROS 2 communication methods, in the next tutorial you'll learn about actions.

> [37] 〔译〕


## 5. Creating a launch file

> 原文：https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Launch/Creating-Launch-Files.html

[1] **Goal:** Create a launch file to run a complex ROS 2 system.

> [1] 〔译〕

[2] **Tutorial level:** Intermediate

> [2] 〔译〕

[3] **Time:** 10 minutes

> [3] 〔译〕

### 5.1 Prerequisites

[4] This tutorial uses the rqt_graph and turtlesim packages.

> [4] 〔译〕

[5] You will also need to use a text editor of your preference.

> [5] 〔译〕

[6] As always, don't forget to source ROS 2 in every new terminal you open.

> [6] 〔译〕

### 5.2 Background

[7] The launch system in ROS 2 is responsible for helping the user describe the configuration of their system and then execute it as described. The configuration of the system includes what programs to run, where to run them, what arguments to pass them, and ROS-specific conventions which make it easy to reuse components throughout the system by giving them each a different configuration.

> [7] 〔译〕

[8] It is also responsible for monitoring the state of the processes launched, and reporting and/or reacting to changes in the state of those processes.

> [8] 〔译〕

[9] Launch files written in XML, YAML, or Python can start and stop different nodes as well as trigger and act on various events. See ../../../How-To-Guides/Launch-file-different-formats for a description of the different formats. The package providing this framework is `launch_ros`, which uses the non-ROS-specific `launch` framework underneath.

> [9] 〔译〕

[10] The design document（https://design.ros2.org/articles/roslaunch.html） details the goal of the design of ROS 2's launch system (not all functionality is currently available).

> [10] 〔译〕

### 5.3 Tasks

#### 5.3.1 Setup

[11] Create a new directory to store your launch files:

> [11] 〔译〕

```console
$ mkdir launch
```

> 〔C1 说明〕

#### 5.3.2 Write the launch file

[12] Let's put together a ROS 2 launch file using the `turtlesim` package and its executables. As mentioned above, this can either be in XML, YAML, or Python.

> [12] 〔译〕

> 〔原文此处有 XML / YAML / Python 标签页，本材料只保留 Python 版〕

[13] Copy and paste the complete code into the `launch/turtlesim_mimic_launch.py` file:

> [13] 〔译〕

```python
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(
            package='turtlesim',
            namespace='turtlesim1',
            executable='turtlesim_node',
            name='sim',
            arguments=['--ros-args', '--log-level', 'info']
        ),
        Node(
            package='turtlesim',
            namespace='turtlesim2',
            executable='turtlesim_node',
            name='sim',
            ros_arguments=['--log-level', 'warn']
        ),
        Node(
            package='turtlesim',
            executable='mimic',
            name='mimic',
            remappings=[
                ('/input/pose', '/turtlesim1/turtle1/pose'),
                ('/output/cmd_vel', '/turtlesim2/turtle1/cmd_vel'),
            ]
        )
    ])
```

> 〔C2 说明〕

##### 5.3.2.1 Examine the launch file

[14] All of the launch files above are launching a system of three nodes, all from the `turtlesim` package. The goal of the system is to launch two turtlesim windows, and have one turtle mimic the movements of the other.

> [14] 〔译〕

[15] When launching the two turtlesim nodes, the primary difference between them is their namespace values. Unique namespaces allow the system to start two nodes without node name or topic name conflicts. Both turtles in this system receive commands over the same topic and publish their pose over the same topic. With unique namespaces, messages meant for different turtles can be distinguished.

> [15] 〔译〕

[16] The two turtlesim nodes also demonstrate different ways to pass arguments to nodes. The first node uses `args` to pass arguments directly to the executable, requiring the `--ros-args` flag for ROS-specific arguments. The second node uses `ros_args` (`ros_arguments` in Python), designed specifically for ROS arguments.

> [16] 〔译〕

[17] Use `args` when mixing ROS and non-ROS arguments (e.g., `my_custom_arg --ros-args --log-level info`), or `ros_args` for cleaner syntax with only ROS arguments like remappings, parameters, or log levels.

> [17] 〔译〕

[18] The final node is also from the `turtlesim` package, but a different executable: `mimic`. This node has added configuration details in the form of remappings. `mimic`'s `/input/pose` topic is remapped to `/turtlesim1/turtle1/pose` and it's `/output/cmd_vel` topic to `/turtlesim2/turtle1/cmd_vel`. This means `mimic` will subscribe to `/turtlesim1/sim`'s pose topic and republish it for `/turtlesim2/sim`'s velocity command topic to subscribe to. In other words, `turtlesim2` will mimic `turtlesim1`'s movements.

> [18] 〔译〕

> 〔原文此处有 XML / YAML / Python 标签页，本材料只保留 Python 版〕

[19] These import statements pull in some Python `launch` modules.

> [19] 〔译〕

```python
from launch import LaunchDescription
from launch_ros.actions import Node
```

> 〔C3 说明〕

[20] Next, the launch description itself begins:

> [20] 〔译〕

```python
def generate_launch_description():
    return LaunchDescription([
    ])
```

> 〔C4 说明〕

[21] The first two actions in the launch description launch the two turtlesim windows with different argument passing approaches:

> [21] 〔译〕

```python
        Node(
            package='turtlesim',
            namespace='turtlesim1',
            executable='turtlesim_node',
            name='sim',
            arguments=['--ros-args', '--log-level', 'info']
        ),
        Node(
            package='turtlesim',
            namespace='turtlesim2',
            executable='turtlesim_node',
            name='sim',
            ros_arguments=['--log-level', 'warn']
        ),
```

> 〔C5 说明〕

[22] The final action launches the mimic node with the remaps:

> [22] 〔译〕

```python
        Node(
            package='turtlesim',
            executable='mimic',
            name='mimic',
            remappings=[
                ('/input/pose', '/turtlesim1/turtle1/pose'),
                ('/output/cmd_vel', '/turtlesim2/turtle1/cmd_vel'),
            ]
        )
```

> 〔C6 说明〕

#### 5.3.3 ros2 launch

[23] To run the launch file created above, enter into the directory you created earlier and run the following command:

> [23] 〔译〕

> 〔原文此处有 XML / YAML / Python 标签页，本材料只保留 Python 版〕

```console
$ cd launch
$ ros2 launch turtlesim_mimic_launch.py
```

> 〔C7 说明〕

**Note**

[24] It is possible to launch a launch file directly (as we do above), or provided by a package. When it is provided by a package, the syntax is:

> [24] 〔译〕

```console
$ ros2 launch <package_name> <launch_file_name>
```

> 〔C8 说明〕

[25] You learned about creating packages in ../../Beginner-Client-Libraries/Creating-Your-First-ROS2-Package.

> [25] 〔译〕

**Note**

[26] For packages with launch files, it is a good idea to add an `exec_depend` dependency on the `ros2launch` package in your package's `package.xml`:

> [26] 〔译〕

```xml
<exec_depend>ros2launch</exec_depend>
```

> 〔C9 说明〕

[27] This helps make sure that the `ros2 launch` command is available after building your package. It also ensures that all launch file formats are recognized.

> [27] 〔译〕

[28] Two turtlesim windows will open, and you will see the following `[INFO]` messages telling you which nodes your launch file has started:

> [28] 〔译〕

```console
[INFO] [launch]: Default logging verbosity is set to INFO
[INFO] [turtlesim_node-1]: process started with pid [11714]
[INFO] [turtlesim_node-2]: process started with pid [11715]
[INFO] [mimic-3]: process started with pid [11716]
```

> 〔C10 说明〕

[29] To see the system in action, open a new terminal and run the `ros2 topic pub` command on the `/turtlesim1/turtle1/cmd_vel` topic to get the first turtle moving:

> [29] 〔译〕

```console
$ ros2 topic pub -r 1 /turtlesim1/turtle1/cmd_vel geometry_msgs/msg/Twist "{linear: {x: 2.0, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: -1.8}}"
```

> 〔C11 说明〕

[30] You will see both turtles following the same path.

> [30] 〔译〕

> 〔原文此处有图：images/mimic.png〕

#### 5.3.4 Introspect the system with rqt_graph

[31] While the system is still running, open a new terminal and run `rqt_graph` to get a better idea of the relationship between the nodes in your launch file.

> [31] 〔译〕

[32] Run the command:

> [32] 〔译〕

```console
$ ros2 run rqt_graph rqt_graph
```

> 〔C12 说明〕

> 〔原文此处有图：images/mimic_graph.png〕

[33] A hidden node (the `ros2 topic pub` command you ran) is publishing data to the `/turtlesim1/turtle1/cmd_vel` topic on the left, which the `/turtlesim1/sim` node is subscribed to. The rest of the graph shows what was described earlier: `mimic` is subscribed to `/turtlesim1/sim`'s pose topic, and publishes to `/turtlesim2/sim`'s velocity command topic.

> [33] 〔译〕

### 5.4 Summary

[34] Launch files simplify running complex systems with many nodes and specific configuration details. You can create launch files using XML, YAML, or Python, and run them using the `ros2 launch` command.

> [34] 〔译〕


## 6. Using ROS 2 launch for large projects

> 原文：https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Launch/Using-ROS2-Launch-For-Large-Projects.html

[1] **Goal:** Learn best practices of managing large projects using ROS 2 launch files.

> [1] 〔译〕

[2] **Tutorial level:** Intermediate

> [2] 〔译〕

[3] **Time:** 20 minutes

> [3] 〔译〕

### 6.1 Background

[4] This tutorial describes some tips for writing launch files for large projects. The focus is on how to structure launch files so they may be reused as much as possible in different situations. Additionally, it covers usage examples of different ROS 2 launch tools, like parameters, YAML files, remappings, namespaces, default arguments, and RViz configs.

> [4] 〔译〕

### 6.2 Prerequisites

[5] This tutorial uses the turtlesim and turtle_tf2_py packages. This tutorial also assumes you have created a new package of build type `ament_python` called `launch_tutorial`.

> [5] 〔译〕

### 6.3 Introduction

[6] Large applications on a robot typically involve several interconnected nodes, each of which can have many parameters. Simulation of multiple turtles in the turtle simulator can serve as a good example. The turtle simulation consists of multiple turtle nodes, the world configuration, and the TF broadcaster and listener nodes.

> [6] 〔译〕

[7] Between all of the nodes, there are a large number of ROS parameters that affect the behavior and appearance of these nodes. ROS 2 launch files allow us to start all nodes and set corresponding parameters in one place. By the end of a tutorial, you will build the `launch_turtlesim_launch` launch file in the `launch_tutorial` package.

> [7] 〔译〕

[8] This launch file will bring up different nodes responsible for the simulation of two turtlesim simulations, starting TF broadcasters and listener, loading parameters, and launching an RViz configuration. In this tutorial, we'll go over this launch file and all related features used.

> [8] 〔译〕

**Attention**

[9] Launch files can be written in XML, YAML, or Python format.

> [9] 〔译〕

[10] Throughout this tutorial, launch files are shown in all three formats using tabs. You can choose whichever format you prefer - they are functionally equivalent. Wherever you see the file name `launch_turtlesim_launch` make sure to use the correct file extension for your launch file type (i.e. `launch_turtlesim_launch.py` for Python, `launch_turtlesim_launch.xml` for XML, and `launch_turtlesim_launch.yaml` for YAML.

> [10] 〔译〕

### 6.4 Writing launch files

#### 6.4.1 Top-level organization

[11] One of the aims in the process of writing launch files should be making them as reusable as possible. This could be done by clustering related nodes and configurations into separate launch files. Afterwards, a top-level launch file dedicated to a specific configuration could be written.

> [11] 〔译〕

[12] This would allow moving between identical robots to be done without changing the launch files at all. Even a change such as moving from a real robot to a simulated one can be done with only a few changes.

> [12] 〔译〕

[13] We will now go over the top-level launch file structure that makes this possible. Firstly, we will create a launch file that will call separate launch files. To do this, let's create a `launch_turtlesim_launch` file in the `/launch` folder of our `launch_tutorial` package.

> [13] 〔译〕

**Attention**

[14] Earlier launch system versions may not support `let` inside `include` statements and require `arg` instead. The syntax is the same: `name` and `value` attributes remain unchanged (e.g., `arg name="target_frame" value="carrot1" /`).

> [14] 〔译〕

> 〔原文此处有 XML / YAML / Python 标签页，本材料只保留 Python 版〕

[15] Copy and paste the complete code into the `launch/launch_turtlesim_launch.py` file:

> [15] 〔译〕

```python
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.substitutions import PathJoinSubstitution
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    launch_dir = PathJoinSubstitution([FindPackageShare('launch_tutorial'), 'launch'])
    return LaunchDescription([
        IncludeLaunchDescription(
            PathJoinSubstitution([launch_dir, 'turtlesim_world_1_launch.py'])
        ),
        IncludeLaunchDescription(
            PathJoinSubstitution([launch_dir, 'turtlesim_world_2_launch.py'])
        ),
        IncludeLaunchDescription(
            PathJoinSubstitution([launch_dir, 'broadcaster_listener_launch.py']),
            launch_arguments={'target_frame': 'carrot1'}.items()
        ),
        IncludeLaunchDescription(
            PathJoinSubstitution([launch_dir, 'mimic_launch.py'])
        ),
        IncludeLaunchDescription(
            PathJoinSubstitution([launch_dir, 'fixed_broadcaster_launch.py'])
        ),
        IncludeLaunchDescription(
            PathJoinSubstitution([launch_dir, 'turtlesim_rviz_launch.py'])
        ),
    ])
```

> 〔C1 说明〕

[16] This launch file includes a set of other launch files. Each of these included launch files contains nodes, parameters, and possibly, nested includes, which pertain to one part of the system. To be exact, we launch two turtlesim simulation worlds, TF broadcaster, TF listener, mimic, fixed frame broadcaster, and RViz nodes.

> [16] 〔译〕

**Note**

[17] Design Tip: Top-level launch files should be short, consist of includes to other files corresponding to subcomponents of the application, and commonly changed parameters.

> [17] 〔译〕

[18] Writing launch files in the following manner makes it easy to swap out one piece of the system, as we'll see later. However, there are cases when some nodes or launch files have to be launched separately due to performance and usage reasons.

> [18] 〔译〕

**Note**

[19] Design tip: Be aware of the tradeoffs when deciding how many top-level launch files your application requires.

> [19] 〔译〕

#### 6.4.2 Parameters

##### 6.4.2.1 Setting parameters in the launch file

[20] We will begin by writing a launch file that will start our first turtlesim simulation. First, create a new file called `turtlesim_world_1_launch`.

> [20] 〔译〕

> 〔原文此处有 XML / YAML / Python 标签页，本材料只保留 Python 版〕

[21] Copy and paste the complete code into the `launch/turtlesim_world_1_launch.py` file:

> [21] 〔译〕

```python
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument('background_r', default_value='0'),
        DeclareLaunchArgument('background_g', default_value='84'),
        DeclareLaunchArgument('background_b', default_value='122'),
        Node(
            package='turtlesim',
            executable='turtlesim_node',
            name='sim',
            parameters=[{
                'background_r': LaunchConfiguration('background_r'),
                'background_g': LaunchConfiguration('background_g'),
                'background_b': LaunchConfiguration('background_b'),
            }]
        ),
    ])
```

> 〔C2 说明〕

[22] This launch file starts the `turtlesim_node` node, which starts the turtlesim simulation, with simulation configuration parameters that are defined and passed to the nodes.

> [22] 〔译〕

##### 6.4.2.2 Loading parameters from YAML file

[23] In the second launch, we will start a second turtlesim simulation with a different configuration. Now create a `turtlesim_world_2_launch` file.

> [23] 〔译〕

> 〔原文此处有 XML / YAML / Python 标签页，本材料只保留 Python 版〕

[24] Copy and paste the complete code into the `launch/turtlesim_world_2_launch.py` file:

> [24] 〔译〕

```python
from launch import LaunchDescription
from launch.substitutions import PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    return LaunchDescription([
        Node(
            package='turtlesim',
            executable='turtlesim_node',
            namespace='turtlesim2',
            name='sim',
            parameters=[PathJoinSubstitution([
                FindPackageShare('launch_tutorial'), 'config', 'turtlesim.yaml'])
            ],
        ),
    ])
```

> 〔C3 说明〕

[25] This launch file will launch the same `turtlesim_node` with parameter values that are loaded directly from the YAML configuration file. Defining arguments and parameters in YAML files make it easy to store and load a large number of variables. It is also worth noting that this YAML file is not another launch file, it is a configuration file for the `turtlesim_node` that sets parameters for the node.

> [25] 〔译〕

[26] In addition, YAML files can be easily exported from the current `ros2 param` list. To learn how to do that, refer to the Understand parameters tutorial.

> [26] 〔译〕

[27] Let's now create a configuration file, `turtlesim.yaml`, in the `/config` folder of our package, which will be loaded by our launch file.

> [27] 〔译〕

```yaml
/turtlesim2/sim:
   ros__parameters:
      background_b: 255
      background_g: 86
      background_r: 150
```

> 〔C4 说明〕

[28] To learn more about using parameters and using YAML files, take a look at the Understand parameters tutorial.

> [28] 〔译〕

##### 6.4.2.3 Using wildcards in YAML files

[29] There are cases when we want to set the same parameters in more than one node. These nodes could have different namespaces or names but still have the same parameters. Defining separate YAML files that explicitly define namespaces and node names is not efficient.

> [29] 〔译〕

[30] A solution is to use wildcard characters, which act as substitutions for unknown characters in a text value, to apply parameters to several different nodes.

> [30] 〔译〕

[31] Now let's create a new `turtlesim_world_3_launch` file similar to `turtlesim_world_2_launch` to include one more `turtlesim_node` node in a new namespace `turtlesim3`:

> [31] 〔译〕

> 〔原文此处有 XML / YAML / Python 标签页，本材料只保留 Python 版〕

[32] Copy and paste the complete code into the `launch/turtlesim_world_3_launch.py` file:

> [32] 〔译〕

```python
from launch import LaunchDescription
from launch.substitutions import PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    return LaunchDescription([
        Node(
            package='turtlesim',
            executable='turtlesim_node',
            namespace='turtlesim3',
            name='sim',
            parameters=[
                PathJoinSubstitution([
                    FindPackageShare('launch_tutorial'), 'config', 'turtlesim.yaml']),
            ],
        ),
    ])
```

> 〔C5 说明〕

[33] Loading the same YAML file, however, will not affect the appearance of the third turtlesim world. The reason is that its parameters are stored under another namespace as shown below:

> [33] 〔译〕

```console
/turtlesim3/sim:
   background_b
   background_g
   background_r
```

> 〔C6 说明〕

[34] Therefore, instead of creating a new configuration for the same node that use the same parameters, we can use wildcards syntax. `/**` will assign all the parameters in every node, despite differences in node names and namespaces.

> [34] 〔译〕

[35] We will now update the `turtlesim.yaml`, in the `/config` folder in the following manner:

> [35] 〔译〕

```yaml
/**:
   ros__parameters:
      background_b: 255
      background_g: 86
      background_r: 150
```

> 〔C7 说明〕

[36] Now include the `turtlesim_world_3_launch` launch description in our main launch file. Using that configuration file in our launch descriptions will assign `background_b`, `background_g`, and `background_r` parameters to specified values in `turtlesim3/sim` and `turtlesim2/sim` nodes.

> [36] 〔译〕

#### 6.4.3 Namespaces

[37] As you may have noticed, we have defined the namespace for the turtlesim world in the `turtlesim_world_2_launch` file. Unique namespaces allow the system to start two similar nodes without node name or topic name conflicts.

> [37] 〔译〕

```python
namespace='turtlesim2',
```

> 〔C8 说明〕

[38] However, if the launch file contains a large number of nodes, defining namespaces for each of them can become tedious. To solve that issue, the `PushROSNamespace` action can be used to define the global namespace for each launch file description. Every nested node will inherit that namespace automatically.

> [38] 〔译〕

**Attention**

[39] `PushROSNamespace` has to be the first action in the list for the following actions to apply the namespace.

> [39] 〔译〕

[40] To do that, firstly, we need to remove the `namespace='turtlesim2'` line from the `turtlesim_world_2_launch` file. Afterwards, we need to update the `launch_turtlesim_launch` to change the include statement to the following:

> [40] 〔译〕

> 〔原文此处有 XML / YAML / Python 标签页，本材料只保留 Python 版〕

```python
from launch.actions import GroupAction
from launch_ros.actions import PushROSNamespace

   ...
   GroupAction(
     actions=[
         PushROSNamespace('turtlesim2'),
         IncludeLaunchDescription(PathJoinSubstitution([launch_dir, 'turtlesim_world_2_launch.py'])),
      ]
   ),
```

> 〔C9 说明〕

[41] As a result, each node in the `turtlesim_world_2_launch` launch description will have a `turtlesim2` namespace.

> [41] 〔译〕

#### 6.4.4 Reusing nodes

[42] Now create a `broadcaster_listener_launch` file.

> [42] 〔译〕

> 〔原文此处有 XML / YAML / Python 标签页，本材料只保留 Python 版〕

[43] Copy and paste the complete code into the `launch/broadcaster_listener_launch.py` file:

> [43] 〔译〕

```python
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration

from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument(
            'target_frame', default_value='turtle1',
            description='Target frame name.',
        ),
        Node(
            package='turtle_tf2_py',
            executable='turtle_tf2_broadcaster',
            name='broadcaster1',
            parameters=[
                {'turtlename': 'turtle1'}
            ],
        ),
        Node(
            package='turtle_tf2_py',
            executable='turtle_tf2_broadcaster',
            name='broadcaster2',
            parameters=[
                {'turtlename': 'turtle2'}
            ],
        ),
        Node(
            package='turtle_tf2_py',
            executable='turtle_tf2_listener',
            name='listener',
            parameters=[
                {'target_frame': LaunchConfiguration('target_frame')}
            ],
        ),
    ])
```

> 〔C10 说明〕

[44] In this file, we have declared the `target_frame` launch argument with a default value of `turtle1`. The default value means that the launch file can receive an argument to forward to its nodes, or in case the argument is not provided, it will pass the default value to its nodes.

> [44] 〔译〕

[45] Afterwards, we use the `turtle_tf2_broadcaster` node two times using different names and parameters during launch. This allows us to duplicate the same node without conflicts.

> [45] 〔译〕

[46] We also start a `turtle_tf2_listener` node and set its `target_frame` parameter that we declared and acquired above.

> [46] 〔译〕

#### 6.4.5 Parameter overrides

[47] Recall that we called the `broadcaster_listener_launch` file in our top-level launch file. In addition to that, we have passed it `target_frame` launch argument as shown below:

> [47] 〔译〕

> 〔原文此处有 XML / YAML / Python 标签页，本材料只保留 Python 版〕

```python
        IncludeLaunchDescription(
            PathJoinSubstitution([launch_dir, 'broadcaster_listener_launch.py']),
            launch_arguments={'target_frame': 'carrot1'}.items()
        ),
```

> 〔C11 说明〕

[48] This syntax allows us to change the default goal target frame to `carrot1`. If you would like `turtle2` to follow `turtle1` instead of the `carrot1`, just remove the line that passes the `target_frame` argument. This will assign `target_frame` its default value, which is `turtle1`.

> [48] 〔译〕

#### 6.4.6 Remapping

[49] Now create a `mimic_launch` file.

> [49] 〔译〕

> 〔原文此处有 XML / YAML / Python 标签页，本材料只保留 Python 版〕

[50] Copy and paste the complete code into the `launch/mimic_launch.py` file:

> [50] 〔译〕

```python
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(
            package='turtlesim',
            executable='mimic',
            name='mimic',
            remappings=[
                ('/input/pose', '/turtle2/pose'),
                ('/output/cmd_vel', '/turtlesim2/turtle1/cmd_vel'),
            ]
        )
    ])
```

> 〔C12 说明〕

[51] This launch file will start the `mimic` node, which will give commands to one turtlesim to follow the other. The node is designed to receive the target pose on the topic `/input/pose`. In our case, we want to remap the target pose from `/turtle2/pose` topic.

> [51] 〔译〕

[52] Finally, we remap the `/output/cmd_vel` topic to `/turtlesim2/turtle1/cmd_vel`. This way `turtle1` in our `turtlesim2` simulation world will follow `turtle2` in our initial turtlesim world.

> [52] 〔译〕

#### 6.4.7 Config files

[53] Let's now create a file called `turtlesim_rviz_launch`.

> [53] 〔译〕

> 〔原文此处有 XML / YAML / Python 标签页，本材料只保留 Python 版〕

[54] Copy and paste the complete code into the `launch/turtlesim_rviz_launch.py` file:

> [54] 〔译〕

```python
from launch import LaunchDescription
from launch.substitutions import PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    return LaunchDescription([
        Node(
            package='rviz2',
            executable='rviz2',
            name='rviz2',
            arguments=['-d', PathJoinSubstitution([
                FindPackageShare('turtle_tf2_py'), 'rviz', 'turtle_rviz.rviz'])],
        ),
    ])
```

> 〔C13 说明〕

[55] This launch file will start the RViz with the configuration file defined in the `turtle_tf2_py` package. This RViz configuration will set the world frame, enable TF visualization, and start RViz with a top-down view.

> [55] 〔译〕

#### 6.4.8 Environment Variables

[56] Let's now create the last launch file called `fixed_broadcaster_launch` in our package.

> [56] 〔译〕

> 〔原文此处有 XML / YAML / Python 标签页，本材料只保留 Python 版〕

[57] Copy and paste the complete code into the `launch/fixed_broadcaster_launch.py` file:

> [57] 〔译〕

```python
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import EnvironmentVariable, LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument(
            'node_prefix',
            default_value=[EnvironmentVariable('USER'), '_'],
            description='prefix for node name'
        ),
        Node(
            package='turtle_tf2_py',
            executable='fixed_frame_tf2_broadcaster',
            name=[LaunchConfiguration('node_prefix'), 'fixed_broadcaster'],
        ),
    ])
```

> 〔C14 说明〕

[58] This launch file shows the way environment variables can be called inside the launch files. Environment variables can be used to define or push namespaces for distinguishing nodes on different computers or robots.

> [58] 〔译〕

**Note**

[59] If you are running the launch file where the `USER` environment variable is not defined (like in the ROS docker file), then you can replace the environment variable reference above with any other word of your liking.

> [59] 〔译〕

### 6.5 Running launch files

#### 6.5.1 Update setup.py

[60] Open `setup.py` and add the following lines so that the launch files from the `launch/` folder and configuration file from the `config/` would be installed. The `data_files` field should now look like this:

> [60] 〔译〕

```python
import os
from glob import glob
from setuptools import setup
...

data_files=[
      ...
      (os.path.join('share', package_name, 'launch'),
         glob('launch/*')),
      (os.path.join('share', package_name, 'config'),
         glob('config/*.yaml')),
      (os.path.join('share', package_name, 'rviz'),
         glob('config/*.rviz')),
   ],
```

> 〔C15 说明〕

#### 6.5.2 Build and run

[61] To finally see the result of our code, build the package and launch the top-level launch file using the following command:

> [61] 〔译〕

> 〔原文此处有 XML / YAML / Python 标签页，本材料只保留 Python 版〕

```console
$ ros2 launch launch_tutorial launch_turtlesim_launch.py
```

> 〔C16 说明〕

[62] You will now see the two turtlesim simulations started. There are two turtles in the first one and one in the second one. In the first simulation, `turtle2` is spawned in the bottom-left part of the world.

> [62] 〔译〕

[63] Its aim is to reach the `carrot1` frame which is five meters away on the x-axis relative to the `turtle1` frame.

> [63] 〔译〕

[64] The `turtlesim2/turtle1` in the second is designed to mimic the behavior of the `turtle2`.

> [64] 〔译〕

[65] If you want to control the `turtle1`, run the teleop node.

> [65] 〔译〕

```console
$ ros2 run turtlesim turtle_teleop_key
```

> 〔C17 说明〕

[66] As a result, you will see a similar picture:

> [66] 〔译〕

> 〔原文此处有图：images/turtlesim_worlds.png〕

[67] In addition to that, the RViz should have started. It will show all turtle frames relative to the `world` frame, whose origin is at the bottom-left corner.

> [67] 〔译〕

> 〔原文此处有图：images/turtlesim_rviz.png〕

### 6.6 Summary

[68] In this tutorial, you learned about various tips and practices of managing large projects using ROS 2 launch files.

> [68] 〔译〕
