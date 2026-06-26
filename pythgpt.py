def get_running_instances_without_owner(response):

    result = []



    # Write your code here

    for reservation in response.get("Reservations",[]):

        for instance in reservation.get("Instances",[]):

            if instance.get("State",{}).get("Name") == "running":

                has_owner_tag = False

                instance_name = instance.get("InstanceId")

                for tag in instance.get("Tags",[]):

                    if tag.get("Key") == "Owner" : 

                        has_owner_tag = True

                        break

                if has_owner_tag == False:

                    result.append(instance_name)



    return result





response = {

    "Reservations": [

        {

            "Instances": [

                {

                    "InstanceId": "i-11111",

                    "State": {

                        "Name": "running"

                    },

                    "Tags": [

                        {

                            "Key": "Owner",

                            "Value": "DevOps"

                        }

                    ]

                },

                {

                    "InstanceId": "i-22222",

                    "State": {

                        "Name": "running"

                    },

                    "Tags": []

                },

                {

                    "InstanceId": "i-33333",

                    "State": {

                        "Name": "stopped"

                    },

                    "Tags": [

                        {

                            "Key": "Owner",

                            "Value": "Platform"

                        }

                    ]

                },

                {

                    "InstanceId": "i-44444",

                    "State": {

                        "Name": "running"

                    }

                }

            ]

        }

    ]

}



print(get_running_instances_without_owner(response))