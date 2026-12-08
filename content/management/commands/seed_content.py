from django.core.management.base import BaseCommand

from content.models import ListItem, Section, SiteSettings
from programs.models import TrainingField


class Command(BaseCommand):
    help = "Load the supplied Go Green Arabic and English content."

    def handle(self, *args, **options):
        settings_obj = SiteSettings.get_solo()

        settings_obj.linkedin = (
            "https://www.linkedin.com/company/go-green-p/"
        )
        settings_obj.instagram = (
            "https://www.instagram.com/go.green.proj?knvt=MWl3ZXU3eGNrdDdj"
        )
        settings_obj.facebook = (
            "https://www.facebook.com/share/19uqKuziHz/"
        )
        settings_obj.footer_text_ar = (
            "جوجرين — وعي. مهارة. استدامة."
        )
        settings_obj.footer_text_en = (
            "Go Green — Awareness. Green Skills. Sustainability."
        )
        settings_obj.save()

        sections = {
            "hero": {
                "title_ar": "وعي. مهارة. استدامة.",
                "title_en": "Awareness. Green Skills. Sustainability.",
                "body_ar": "جوجرين",
                "body_en": "Go Green",
            },
            "about": {
                "title_ar": "من نحن",
                "title_en": "About Us",
                "body_ar": (
                    "جوجرين مشروع متخصص في التدريب وتنمية المهارات الخضراء، "
                    "يهدف إلى نشر الوعي البيئي وتمكين الأفراد والمهنيين "
                    "ورواد الأعمال والشركات من اكتساب معارف ومهارات عملية "
                    "تساعدهم على تبنّي ممارسات أكثر استدامة.\n\n"
                    "نعمل من خلال تصميم وتنفيذ برامج تدريبية تطبيقية في "
                    "مجالات الزراعة المستدامة، وإدارة النفايات والاقتصاد "
                    "الدائري، والعمارة والتصميم المستدام، والطاقة المتجددة، "
                    "والابتكار في منتجات البن، وريادة الأعمال الخضراء "
                    "واستدامة المؤسسات، وصناعة المحتوى البيئي.\n\n"
                    "نؤمن بأن الاستدامة تبدأ بالمعرفة، وتنمو بالمهارة، "
                    "وتتحقق بالممارسة."
                ),
                "body_en": (
                    "Go Green is a training project focused on developing "
                    "green skills and raising environmental awareness. We "
                    "aim to help individuals, professionals, entrepreneurs, "
                    "and businesses gain practical knowledge and skills that "
                    "support more sustainable practices.\n\n"
                    "We design and deliver hands-on training programs in "
                    "Sustainable Agriculture, Waste Management and Circular "
                    "Economy, Sustainable Architecture and Design, Renewable "
                    "Energy, Coffee and Creative Product Innovation, Green "
                    "Entrepreneurship and Corporate Sustainability, and "
                    "Environmental Content Creation.\n\n"
                    "We believe that sustainability starts with knowledge, "
                    "grows through skills, and becomes real through practice."
                ),
            },
            "vision": {
                "title_ar": "رؤيتنا",
                "title_en": "Our Vision",
                "body_ar": (
                    "أن نكون منصة تدريبية رائدة في تنمية المهارات الخضراء "
                    "وتعزيز ثقافة الاستدامة، والمساهمة في بناء مجتمع أكثر "
                    "وعيًا وقدرة على ابتكار وتطبيق حلول مستدامة."
                ),
                "body_en": (
                    "To become a leading training platform in developing "
                    "green skills and promoting a culture of sustainability, "
                    "contributing to a more aware community that can create "
                    "and apply sustainable solutions."
                ),
            },
            "mission": {
                "title_ar": "رسالتنا",
                "title_en": "Our Mission",
                "body_ar": (
                    "تقديم برامج تدريبية تطبيقية ومتخصصة تمكّن الأفراد "
                    "والمهنيين ورواد الأعمال والمؤسسات من اكتساب المهارات "
                    "الخضراء، وتبنّي الممارسات المستدامة، وتحويل المعرفة "
                    "والأفكار إلى حلول ومشاريع تسهم في حماية البيئة وتحقيق "
                    "التنمية المستدامة."
                ),
                "body_en": (
                    "To provide practical and specialized training programs "
                    "that help individuals, professionals, entrepreneurs, "
                    "and organizations develop green skills, adopt "
                    "sustainable practices, and turn knowledge and ideas into "
                    "solutions and projects that protect the environment and "
                    "support sustainable development."
                ),
            },
        }

        for key, values in sections.items():
            Section.objects.update_or_create(
                key=key,
                defaults={
                    **values,
                    "is_published": True,
                },
            )

        objectives = [
            (
                "نشر الوعي البيئي وتعزيز ثقافة الاستدامة في المجتمع.",
                "Raise environmental awareness and promote a culture of "
                "sustainability in the community.",
            ),
            (
                "تنمية المهارات العملية والتقنية في المجالات الخضراء من "
                "خلال برامج تدريبية تطبيقية.",
                "Develop practical and technical skills in green fields "
                "through hands-on training programs.",
            ),
            (
                "تشجيع تبنّي الممارسات المستدامة في المنازل وأماكن العمل "
                "والمشاريع والمؤسسات.",
                "Encourage sustainable practices at home, in workplaces, "
                "businesses, and organizations.",
            ),
            (
                "دعم ريادة الأعمال الخضراء وتشجيع تطوير مشاريع ومنتجات "
                "صديقة للبيئة.",
                "Support green entrepreneurship and encourage eco-friendly "
                "projects and products.",
            ),
            (
                "تعزيز كفاءة استخدام الموارد الطبيعية وتقليل الهدر "
                "والنفايات.",
                "Promote the efficient use of natural resources and reduce "
                "waste.",
            ),
            (
                "تمكين الشباب والمهتمين من اكتساب مهارات جديدة تفتح أمامهم "
                "فرصًا للتعلم والعمل.",
                "Help young people and others interested in sustainability "
                "gain new skills and opportunities.",
            ),
            (
                "تعزيز دور الإعلام وصناعة المحتوى في نشر المعرفة البيئية "
                "والتأثير الإيجابي في المجتمع.",
                "Promote the role of media and content creation in sharing "
                "environmental knowledge and creating positive change.",
            ),
        ]

        self._seed_list("objective", objectives)

        values = [
            (
                "الاستدامة",
                "Sustainability",
                "نجعل الاستدامة أساسًا في توجهاتنا وبرامجنا وممارساتنا.",
                "We make sustainability the foundation of our goals, "
                "programs, and practices.",
            ),
            (
                "التطبيق العملي",
                "Practical Learning",
                "نؤمن بأن اكتساب المهارة يتحقق بالممارسة والتجربة.",
                "We believe that skills are developed through practice "
                "and experience, not theory alone.",
            ),
            (
                "الابتكار",
                "Innovation",
                "نشجع التفكير الإبداعي وتطوير حلول وأفكار جديدة.",
                "We encourage creative thinking and new ideas and solutions.",
            ),
            (
                "المسؤولية",
                "Responsibility",
                "نعزز المسؤولية تجاه البيئة والمجتمع والموارد الطبيعية.",
                "We promote responsibility towards the environment, society, "
                "and natural resources.",
            ),
            (
                "التعاون",
                "Collaboration",
                "نؤمن بأهمية الشراكات وتبادل الخبرات والعمل المشترك.",
                "We believe in partnerships, knowledge sharing, and working "
                "together.",
            ),
            (
                "التطوير المستمر",
                "Continuous Development",
                "نحرص على تطوير برامجنا ومحتوانا وأساليبنا التدريبية.",
                "We are committed to continuously improving our programs "
                "and training methods.",
            ),
        ]

        self._seed_titled_list("value", values)

        principles = [
            (
                "التعلّم بالممارسة",
                "Learning by Doing",
                "نركز على التدريب التطبيقي والتجارب الواقعية.",
                "We focus on hands-on training and real-life experiences.",
            ),
            (
                "حلول واقعية وقابلة للتطبيق",
                "Practical and Realistic Solutions",
                "نقدم معرفة وحلولًا تراعي احتياجات المجتمع والموارد المتاحة.",
                "We provide knowledge and solutions that consider community "
                "needs and available resources.",
            ),
            (
                "الشمول وإتاحة المعرفة",
                "Inclusion and Access to Knowledge",
                "نوفر فرص التعلم لمختلف الفئات والاهتمامات والخلفيات.",
                "We make learning opportunities available to people from "
                "different backgrounds.",
            ),
            (
                "الأثر قبل المظاهر",
                "Impact Over Appearance",
                "نهتم بالمهارات والنتائج والتغيير الإيجابي.",
                "We focus on skills, results, and positive change.",
            ),
            (
                "المعرفة الموثوقة",
                "Reliable Knowledge",
                "نعتمد على محتوى متخصص ومدربين ذوي خبرة.",
                "We use specialized content and experienced trainers.",
            ),
            (
                "الترابط بين البيئة والاقتصاد والمجتمع",
                "Connecting Environment, Economy, and Society",
                "ننظر إلى الاستدامة كتوازن بين البيئة وجودة الحياة والفرص "
                "الاقتصادية.",
                "We see sustainability as a balance between the environment, "
                "quality of life, and economic opportunities.",
            ),
        ]

        self._seed_titled_list("principle", principles)

        fields = [
            (
                "الزراعة المستدامة",
                "Sustainable Agriculture",
                "تعزيز الممارسات الزراعية الصديقة للبيئة وتحسين إنتاج الغذاء "
                "بكفاءة.",
                "Promoting environmentally friendly farming practices and "
                "improving food production efficiently.",
                "sustainable-agriculture",
            ),
            (
                "إدارة النفايات والاقتصاد الدائري",
                "Waste Management & Circular Economy",
                "تنمية مهارات فرز وإدارة النفايات وإعادة تدويرها وتحويل "
                "المخلفات إلى موارد.",
                "Developing skills in waste sorting, management, recycling, "
                "and turning waste into valuable resources.",
                "waste-management-circular-economy",
            ),
            (
                "العمارة والتصميم المستدام",
                "Sustainable Architecture & Design",
                "تصميم حلول معمارية وداخلية مبتكرة ومستدامة تعظم كفاءة الطاقة "
                "والموارد.",
                "Creating innovative sustainable architectural and interior "
                "design solutions that use energy and resources efficiently.",
                "sustainable-architecture-design",
            ),
            (
                "الطاقة المتجددة",
                "Renewable Energy",
                "تعزيز المعرفة بتقنيات الطاقة النظيفة والمتجددة وتطبيق حلول "
                "عملية.",
                "Building knowledge of clean and renewable energy "
                "technologies and applying practical solutions.",
                "renewable-energy",
            ),
            (
                "البن والابتكار الإبداعي",
                "Coffee & Creative Product Innovation",
                "تحويل الأفكار المرتبطة بمنتجات البن ومشتقاته إلى منتجات "
                "مبتكرة.",
                "Turning creative ideas related to coffee products and "
                "by-products into innovative products.",
                "coffee-product-innovation",
            ),
            (
                "ريادة الأعمال الخضراء واستدامة المؤسسات",
                "Green Entrepreneurship & Corporate Sustainability",
                "تطوير مشاريع خضراء وإدارة الموارد بكفاءة وتقليل الهدر.",
                "Developing green businesses, using resources efficiently, "
                "and reducing waste.",
                "green-entrepreneurship-corporate-sustainability",
            ),
            (
                "صناعة المحتوى البيئي",
                "Environmental Content Creation",
                "إنتاج محتوى بيئي هادف ومؤثر عبر المنصات الرقمية والإعلامية.",
                "Creating meaningful environmental content across digital "
                "and media platforms.",
                "environmental-content-creation",
            ),
        ]

        for index, (
            title_ar,
            title_en,
            summary_ar,
            summary_en,
            slug,
        ) in enumerate(fields, start=1):
            TrainingField.objects.update_or_create(
                slug=slug,
                defaults={
                    "title_ar": title_ar,
                    "title_en": title_en,
                    "summary_ar": summary_ar,
                    "summary_en": summary_en,
                    "order": index,
                    "is_published": True,
                },
            )

        self.stdout.write(
            self.style.SUCCESS(
                "Go Green content seeded successfully."
            )
        )

    def _seed_list(self, kind, values):
        for index, (text_ar, text_en) in enumerate(
            values,
            start=1,
        ):
            ListItem.objects.update_or_create(
                kind=kind,
                order=index,
                defaults={
                    "text_ar": text_ar,
                    "text_en": text_en,
                    "is_published": True,
                },
            )

    def _seed_titled_list(self, kind, values):
        for index, (
            title_ar,
            title_en,
            text_ar,
            text_en,
        ) in enumerate(values, start=1):
            ListItem.objects.update_or_create(
                kind=kind,
                order=index,
                defaults={
                    "title_ar": title_ar,
                    "title_en": title_en,
                    "text_ar": text_ar,
                    "text_en": text_en,
                    "is_published": True,
                },
            )
