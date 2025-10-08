{
  "cells": [
    {
      "cell_type": "code",
      "execution_count": null,
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "9l4lHxt-oLiu",
        "outputId": "5a898946-cbb9-4368-a970-27309cfe2ed8"
      },
      "outputs": [],
      "source": [
        "# Install streamlit (no error)\n",
        "!pip install streamlit\n"
      ]
    },
    {
      "cell_type": "code",
      "execution_count": null,
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "7O3rpomppXGJ",
        "outputId": "b36bb327-64b6-496e-fc2a-d71d9643dd8a"
      },
      "outputs": [],
      "source": [
        "# Simple streamlit display (no error)\n",
        "import streamlit as st\n",
        "st.title(\"welcome streamlit\")\n",
        "st.header(\"this is header\")\n",
        "st.subheader(\"this is subheader\")\n",
        "formula = 'a+b'\n",
        "st.latex(formula)\n",
        "python_code = '''\n",
        "a = 9\n",
        "b = 4\n",
        "c = 78\n",
        "v = a + b + c\n",
        "print(v)\n",
        "'''\n",
        "st.code(python_code, language='python')\n",
        "st.header(\"Python\")\n",
        "st.caption(\"python is good lang\")\n"
      ]
    },
    {
      "cell_type": "code",
      "execution_count": null,
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "F928cWpor3ML",
        "outputId": "f941e3bb-c9bd-457d-f459-283ccca07f13"
      },
      "outputs": [],
      "source": [
        "# Show image and video (corrected, no error)\n",
        "import streamlit as st\n",
        "from pathlib import Path\n",
        "\n",
        "img_path = '/content/LINEar bias.jpg'\n",
        "video_path = '/content/flower_vid.mp4'\n",
        "\n",
        "if Path(img_path).exists():\n",
        "    st.image(img_path, caption=\"flower\", width=500)\n",
        "else:\n",
        "    st.warning(f\"Image not found: {img_path}\")\n",
        "\n",
        "st.header(\"display flower video\")\n",
        "if Path(video_path).exists():\n",
        "    with open(video_path, 'rb') as loc:\n",
        "        vid_bytes = loc.read()\n",
        "    st.video(vid_bytes)\n",
        "else:\n",
        "    st.warning(f\"Video not found: {video_path}\")\n"
      ]
    },
    {
      "cell_type": "code",
      "execution_count": null,
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "hZeI8uZg09Lx",
        "outputId": "5d6500e5-0f19-4fcf-9014-35574b7dcd15"
      },
      "outputs": [],
      "source": [
        "# Button widgets (no error)\n",
        "import streamlit as st\n",
        "st.subheader(\"Checkboxes\")\n",
        "st.caption(\"click the button below\")\n",
        "agree = st.checkbox(\"agree\", value=True)\n",
        "ml = st.checkbox(\"machine\")\n",
        "if agree:\n",
        "    st.write(\"yes\")\n",
        "if ml:\n",
        "    st.write(\"yes machine learning\")\n"
      ]
    },
    {
      "cell_type": "code",
      "execution_count": null,
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "2RIAmR7s5jOV",
        "outputId": "e1b68278-aca2-4bad-ac7d-4a84990652bb"
      },
      "outputs": [],
      "source": [
        "# Radio button (no error)\n",
        "import streamlit as st\n",
        "st.header('Radio')\n",
        "radio_button = st.radio(\"what is your fav color?\", ('white', 'yellow', 'blue', 'red'))\n",
        "st.write('your fav color is', radio_button)\n"
      ]
    },
    {
      "cell_type": "code",
      "execution_count": null,
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "hzaZYtpu-ktK",
        "outputId": "023a0238-49a9-4592-b8f9-3b69b2686c83"
      },
      "outputs": [],
      "source": [
        "# Selectbox (no error)\n",
        "import streamlit as st\n",
        "st.header('Selectbox')\n",
        "select_box = st.selectbox(\"what is your fav color?\", ('white', 'yellow', 'blue', 'red'))\n",
        "st.write('your fav color is', select_box)\n"
      ]
    },
    {
      "cell_type": "code",
      "execution_count": null,
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "pMsGLjjq_UF4",
        "outputId": "58a7aa39-d1d8-44e2-dc30-2bb0a1a10a37"
      },
      "outputs": [],
      "source": [
        "# Multiselect (no error)\n",
        "import streamlit as st\n",
        "st.header('Multiselect')\n",
        "select_box = st.multiselect(\"what is your fav color?\", ['white', 'yellow', 'blue', 'red'])\n",
        "st.write('your fav color is', select_box)\n"
      ]
    },
    {
      "cell_type": "code",
      "execution_count": null,
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "hVmdV5CxAba9",
        "outputId": "e669a05f-1b93-4698-c5d7-8a0daafe4388"
      },
      "outputs": [],
      "source": [
        "# Slider (no error)\n",
        "import streamlit as st\n",
        "st.subheader(\"Slider\")\n",
        "salary_range = st.slider(\"What is the range of salary you expect?\", 0, 100000, 1000)\n",
        "st.write('your salary range is', salary_range)\n"
      ]
    },
    {
      "cell_type": "code",
      "execution_count": 1,
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "rTTQ_6k-BSIr",
        "outputId": "583bfd6e-3bd4-47a0-8277-9385c59f95ae"
      },
      "outputs": [],
      "source": [
        "# Text input, number input, text area, date input (no error)\n",
        "import streamlit as st\n",
        "st.subheader(\"Text Input\")\n",
        "with st.container():\n",
        "    name = st.text_input('name')\n",
        "    age = st.number_input('age', min_value=0, max_value=100, value=15, step=1)\n",
        "    description = st.text_area('description')\n",
        "    dob = st.date_input('dob')\n",
        "    submit = st.button(\"submit info\")\n",
        "    if submit:\n",
        "        info_dict = {'name': name, 'age': age, 'description': description, 'dob': dob}\n",
        "        st.write(info_dict)\n"
      ]
    },
    {
      "cell_type": "code",
      "execution_count": null,
      "metadata": {
        "id": "4UVZK4-RDVdj"
      },
      "outputs": [],
      "source": [
        "# File uploader (corrected syntax error)\n",
        "import streamlit as st\n",
        "import os\n",
        "fileup = st.file_uploader(\"choose file\")\n",
        "save_file = st.button('save file')\n",
        "if save_file:\n",
        "    if fileup is not None:\n",
        "        os.makedirs('./folder', exist_ok=True)\n",
        "        with open(os.path.join(\"./folder\", fileup.name), mode='wb') as f:\n",
        "            f.write(fileup.getbuffer())\n",
        "        st.success(\"file successfully saved\")\n"
      ]
    }
  ],
  "metadata": {
    "colab": {
      "provenance": []
    },
    "kernelspec": {
      "display_name": "Python 3",
      "name": "python3"
    },
    "language_info": {
      "name": "python"
    }
  },
  "nbformat": 4,
  "nbformat_minor": 0
}
